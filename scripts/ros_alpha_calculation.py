#!/usr/bin/env python

import wsr_module
from wsr_toolbox_cpp.msg import wsr_aoa, wsr_aoa_array
from os.path import expanduser
import rospy
from std_msgs.msg import Bool, Float32MultiArray
import subprocess
import time
import argparse
import os
import numpy as np
from scipy.stats import norm
import json

class Alpha_Calculator:
    def __init__ (self):
        rospy.init_node('alpha_calculation_node')
        self.d_type = rospy.get_param('~d_type', 'gt')
        self.config_fn = rospy.get_param('~config_fn', '/home/orhaneren/Adversarial_Hyp/config_3D_SAR_spoofing_8_robots.json')
        self.azimuth_record_file = '/home/orhaneren/Adversarial_Hyp/data/angles/azimuth.txt'
        self.elevation_record_file = '/home/orhaneren/Adversarial_Hyp/data/angles/elevation.txt'
        self.dummy_mean = 0.5
        self.min_num_peaks = 3

	#Ros publishers
        self.pub_alpha_values = rospy.Publisher('alpha_values', Float32MultiArray, queue_size=10, latch=True)
        self.pub_change_alpha_flag = rospy.Publisher('alpha_flag', Bool, queue_size=10)  
	#Ros subscribers  
        self.sub_start_alpha_calculation = rospy.Subscriber('start_alpha_calculation', Bool, self.callback_alpha)
	
        self.wsr_obj = wsr_module.PyWSR_Module(self.config_fn, self.d_type)
	#Alpha calculation parameters
        self.sig_phi_squared = 0.15
        self.sig_thet_squared = self.sig_phi_squared
        self.all_robot_ids = self.get_robot_ids()
        
        rospy.loginfo("Waiting for new request...")
        rospy.spin()
        
    def get_robot_ids(self):
        robot_ids = []
        with open(self.config_fn, 'r') as f:
            config_dict = json.load(f)
        for key in config_dict["input_TX_channel_csi_fn"]["value"]:
    	    robot_ids.append(key)
        return robot_ids
        
    def callback_alpha(self, msg):
        if msg.data:
            rospy.loginfo("Starting alpha calculation...")
            aoa_toolbox = self.wsr_obj.AOA_profile()
            #tx_aoa_array = wsr_aoa_array()
            #tx_aoa_array.header.stamp = rospy.Time.now() 
            #tx_aoa_array.header.frame_id = "wsr_angle"
            tx_aoa_dict = {}
            
            for key, val in aoa_toolbox.items():
                #tx_aoa = wsr_aoa()
                #tx_aoa.id = key
                #tx_aoa.profile_variance = val[0][0]
                #tx_aoa.aoa_azimuth = val[1]
                #tx_aoa.aoa_elevation = val[2]
                #tx_aoa_array.aoa_array.append(tx_aoa)
                
                tx_values = {}
                tx_values["var"] = val[0][0]
                tx_values["azimuth"] = val[1]
                tx_values["elevation"] = val[2]
                tx_values["num_top_peaks"] = val[3][0]
                tx_aoa_dict[key.decode("utf-8")] = tx_values
                
            alphas = self.calculate_alpha(tx_aoa_dict)
            msg = Float32MultiArray()
            msg.data = alphas
            self.pub_alpha_values.publish(msg)
            rospy.loginfo("Alpha values are published")
            self.pub_change_alpha_flag.publish(True)
            self.record_angles(tx_aoa_dict)
    
    def calculate_alpha(self, tx_aoa_array):
        azimuth_data = []
        elevation_data = []
        robot_ids = []
        # find min number of elements
        min_num_peaks = 10
        for robot_id, val in tx_aoa_array.items():
            if int(val["num_top_peaks"]) < min_num_peaks:
                min_num_peaks = int(val["num_top_peaks"])
        min_num_peaks = max(min_num_peaks,self.min_num_peaks)
        
        for robot_id, val in tx_aoa_array.items():
            azimuth_data.append(sorted(val["azimuth"][0:min_num_peaks]))
            elevation_data.append(sorted(val["elevation"][0:min_num_peaks]))
            robot_ids.append(robot_id)

        num_robots = len(azimuth_data)
        similarity_mat = np.zeros((num_robots,num_robots))
        # This implementation depends on the order of robots in data. 
        for i in range(num_robots):
            i_azimuth = np.deg2rad(np.array(azimuth_data[i]))
            i_elevation = np.deg2rad(np.array(elevation_data[i]))
            for j in range(i+1,num_robots):
                j_azimuth = np.deg2rad(np.array(azimuth_data[j]))
                j_elevation = np.deg2rad(np.array(elevation_data[j]))
                
                azimuth_pdfs = norm.pdf(i_azimuth-j_azimuth,0,2*self.sig_phi_squared)/norm.pdf(0,0,2*self.sig_phi_squared)
                elevation_pdfs = norm.pdf(i_elevation-j_elevation,0,2*self.sig_thet_squared)/norm.pdf(0,0,2*self.sig_thet_squared)
                similarity_measure = np.prod(azimuth_pdfs)*np.prod(elevation_pdfs)
                # similarity measure is symmetrical
                similarity_mat[i,j]=similarity_measure
                similarity_mat[j,i]=similarity_measure

        alpha_values = list(np.prod(1-similarity_mat, axis=1))
        for robot_id in self.all_robot_ids:
            if robot_id not in robot_ids:
                robot_ids.append(robot_id)
                alpha_values.append(self.dummy_mean)
        
        
        # Sort alpha values according to the robot id
        alpha_values_sorted = [x for _, x in sorted(zip(robot_ids, alpha_values))]
        print_arr = []
        for robot,alpha in zip(sorted(robot_ids),alpha_values_sorted):
            print_arr.append("{} : {}".format(robot,alpha))
        print(print_arr)
        
	
        return alpha_values_sorted

    def record_angles(self, tx_aoa_array):
        azimuth_data = []
        elevation_data = []
        robot_ids = []
        min_num_peaks = 10
        
        for robot_id, val in tx_aoa_array.items():
            if int(val["num_top_peaks"]) < min_num_peaks:
                min_num_peaks = int(val["num_top_peaks"])
	
        min_num_peaks = max(min_num_peaks,self.min_num_peaks)
        for robot_id, val in tx_aoa_array.items():
            azimuth_data.append('{}:{}'.format(robot_id,sorted(val["azimuth"][0:min_num_peaks])))
            elevation_data.append('{}:{}'.format(robot_id,sorted(val["elevation"][0:min_num_peaks])))
            robot_ids.append(robot_id)
        
        """
        for robot in tx_aoa_array.aoa_array:
            robot.aoa_azimuth.sort()
            robot.aoa_elevation.sort()
            azimuth_data.append('{}:{}'.format(robot.id,robot.aoa_azimuth))
            elevation_data.append('{}:{}'.format(robot.id,robot.aoa_elevation))
            robot_ids.append(robot.id)
        """
        azimuth_data_sorted = [x for _, x in sorted(zip(robot_ids, azimuth_data))]
        elevation_data_sorted = [x for _, x in sorted(zip(robot_ids, elevation_data))]
        
        # Record the data into a txt file
        with open(self.azimuth_record_file, mode='a', encoding='utf-8') as record_file:
            record_file.write('\n'.join(azimuth_data_sorted))
            record_file.write('\n')
            record_file.write('---------------------------------------------------------------------------------------------------\n')
        with open(self.elevation_record_file, mode='a', encoding='utf-8') as record_file:
            record_file.write('\n'.join(elevation_data_sorted))
            record_file.write('\n')
            record_file.write('---------------------------------------------------------------------------------------------------\n')
           

if __name__ == '__main__':
    try:
        #parser = argparse.ArgumentParser(description='Get the inputs.')
        #parser.add_argument('--tx_username', type=str)
        #args = parser.parse_args()
        Alpha_Calculator()
    except rospy.ROSInterruptException:
        pass
