#!/usr/bin/env python

import rospy
from std_msgs.msg import Bool
import subprocess
import time
import argparse
import os

class CSI_Tester:
    def __init__ (self, robot_un, robot_ip, tx1_un, tx1_ip, tx2_un, tx2_ip, tx3_un, tx3_ip, tx4_un, tx4_ip, tx5_un, tx5_ip, tx6_un, tx6_ip, tx7_un, tx7_ip, tx8_un, tx8_ip, tx9_un, tx9_ip, tx10_un, tx10_ip, tx11_un, tx11_ip, tx12_un, tx12_ip, packet_len, ts=3):
        #self.pub = rospy.Publisher('verify_csi', Bool, queue_size=10)
        #self.sub = rospy.Subscriber('run_test_1', Bool, self.callback)
        self.pub_collection = rospy.Publisher('start_collection', Bool, queue_size=10)
        self.pub_fetch = rospy.Publisher('fetch_data', Bool, queue_size=10)
        self.pub_calculate_alpha = rospy.Publisher('start_alpha_calculation', Bool, queue_size=10)
        
        self.sub_start_experiment = rospy.Subscriber('start_experiment', Bool, self.start_experiment)
        self.sub_collection = rospy.Subscriber('start_collection', Bool, self.data_collection)
        self.sub_fetch = rospy.Subscriber('fetch_data', Bool, self.fetch)
        self.sub_change_alpha_flag = rospy.Subscriber('alpha_flag', Bool, self.set_alpha_flag_true)
  
        
        self.flag_data_collected = False
        self.flag_alpha_calculated = False
        self.verify_csi_data = Bool()
        self.verify_csi_data.data = True
        rospy.init_node('csi_online_data_test1', anonymous=True)
        self.home_dir = os.path.expanduser('~')
        self.robot_username=robot_un
        self.robot_ip=robot_ip
        self.packet_length=packet_len #this is actually number of tx robots :)
        self.tx_node1_username=tx1_un
        self.tx_node1_ip=tx1_ip
        self.tx_node2_username=tx2_un
        self.tx_node2_ip=tx2_ip
        self.tx_node3_username=tx3_un
        self.tx_node3_ip=tx3_ip
        self.tx_node4_username=tx4_un
        self.tx_node4_ip=tx4_ip
        self.tx_node5_username=tx5_un
        self.tx_node5_ip=tx5_ip
        self.tx_node6_username=tx6_un
        self.tx_node6_ip=tx6_ip
        self.tx_node7_username=tx7_un
        self.tx_node7_ip=tx7_ip
        self.tx_node8_username=tx8_un
        self.tx_node8_ip=tx8_ip
        self.tx_node9_username=tx9_un
        self.tx_node9_ip=tx9_ip
        self.tx_node10_username=tx10_un
        self.tx_node10_ip=tx10_ip
        self.tx_node11_username=tx11_un
        self.tx_node11_ip=tx11_ip
        self.tx_node12_username=tx12_un
        self.tx_node12_ip=tx12_ip
        self.data_collection_time = ts
        rospy.loginfo("Waiting for new request...")
        rospy.spin()
        
    def start_experiment(self, msg):
        if msg.data:
            rospy.loginfo("Received new request.")
            rospy.loginfo("Starting Data colletion...")
            subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/start_remote_csi.sh', 
                            self.robot_username,
                            self.robot_ip,
                            self.packet_length,
                            self.tx_node1_username,
                            self.tx_node1_ip,
                            self.tx_node2_username,
                            self.tx_node2_ip,
                            self.tx_node3_username,
                            self.tx_node3_ip,
                            self.tx_node4_username,
                            self.tx_node4_ip,
                            self.tx_node5_username,
                            self.tx_node5_ip,
                            self.tx_node6_username,
                            self.tx_node6_ip,
                            self.tx_node7_username,
                            self.tx_node7_ip,
                            self.tx_node8_username,
                            self.tx_node8_ip,
                            self.tx_node9_username,
                            self.tx_node9_ip,
                            self.tx_node10_username,
                            self.tx_node10_ip,
                            self.tx_node11_username,
                            self.tx_node11_ip,
                            self.tx_node12_username,
                            self.tx_node12_ip
                            ])

            #Wait for 5 seconds to collect data
            rospy.loginfo("Collecting data..")
            time.sleep(self.data_collection_time) 
            
            #Stop remote csi
            subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/stop_remote_csi.sh', 
                            self.robot_username,
                            self.robot_ip,
                            self.tx_node1_username,
                            self.tx_node1_ip,
                            self.tx_node2_username,
                            self.tx_node2_ip,
                            self.tx_node3_username,
                            self.tx_node3_ip,
                            self.tx_node4_username,
                            self.tx_node4_ip,
                            self.tx_node5_username,
                            self.tx_node5_ip,
                            self.tx_node6_username,
                            self.tx_node6_ip,
                            self.tx_node7_username,
                            self.tx_node7_ip,
                            self.tx_node8_username,
                            self.tx_node8_ip,
                            self.tx_node9_username,
                            self.tx_node9_ip,
                            self.tx_node10_username,
                            self.tx_node10_ip,
                            self.tx_node11_username,
                            self.tx_node11_ip,
                            self.tx_node12_username,
                            self.tx_node12_ip])

            #wait for 1 second
            time.sleep(5)
            rospy.loginfo("Data collection done. Fetching data..")
            #Fetch csi data
            subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/collect_csi.sh', 
                            self.robot_username,
                            self.robot_ip,
                            self.tx_node1_username,
                            self.tx_node1_ip,
                            self.tx_node2_username,
                            self.tx_node2_ip,
                            self.tx_node3_username,
                            self.tx_node3_ip,
                            self.tx_node4_username,
                            self.tx_node4_ip,
                            self.tx_node5_username,
                            self.tx_node5_ip,
                            self.tx_node6_username,
                            self.tx_node6_ip,
                            self.tx_node7_username,
                            self.tx_node7_ip,
                            self.tx_node8_username,
                            self.tx_node8_ip,
                            self.tx_node9_username,
                            self.tx_node9_ip,
                            self.tx_node10_username,
                            self.tx_node10_ip,
                            self.tx_node11_username,
                            self.tx_node11_ip,
                            self.tx_node12_username,
                            self.tx_node12_ip])

            #wait for 2 seconds
            time.sleep(3)
            self.pub_calculate_alpha.publish(True)
            self.pub_collection.publish(True)
            
    def data_collection(self, msg):
        if msg.data:
            rospy.loginfo("Starting Data colletion...")
            subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/start_remote_csi.sh', 
                            self.robot_username,
                            self.robot_ip,
                            self.packet_length,
                            self.tx_node1_username,
                            self.tx_node1_ip,
                            self.tx_node2_username,
                            self.tx_node2_ip,
                            self.tx_node3_username,
                            self.tx_node3_ip,
                            self.tx_node4_username,
                            self.tx_node4_ip,
                            self.tx_node5_username,
                            self.tx_node5_ip,
                            self.tx_node6_username,
                            self.tx_node6_ip,
                            self.tx_node7_username,
                            self.tx_node7_ip,
                            self.tx_node8_username,
                            self.tx_node8_ip,
                            self.tx_node9_username,
                            self.tx_node9_ip,
                            self.tx_node10_username,
                            self.tx_node10_ip,
                            self.tx_node11_username,
                            self.tx_node11_ip,
                            self.tx_node12_username,
                            self.tx_node12_ip])

            #Wait for 5 seconds to collect data
            rospy.loginfo("Collecting data..")
            time.sleep(self.data_collection_time) 
            
            #Stop remote csi
            subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/stop_remote_csi.sh', 
                            self.robot_username,
                            self.robot_ip,
                            self.tx_node1_username,
                            self.tx_node1_ip,
                            self.tx_node2_username,
                            self.tx_node2_ip,
                            self.tx_node3_username,
                            self.tx_node3_ip,
                            self.tx_node4_username,
                            self.tx_node4_ip,
                            self.tx_node5_username,
                            self.tx_node5_ip,
                            self.tx_node6_username,
                            self.tx_node6_ip,
                            self.tx_node7_username,
                            self.tx_node7_ip,
                            self.tx_node8_username,
                            self.tx_node8_ip,
                            self.tx_node9_username,
                            self.tx_node9_ip,
                            self.tx_node10_username,
                            self.tx_node10_ip,
                            self.tx_node11_username,
                            self.tx_node11_ip,
                            self.tx_node12_username,
                            self.tx_node12_ip])

            #wait for 1 second
            time.sleep(1)
            rospy.loginfo("Data collection done.")
            self.flag_data_collected = True
            self.pub_fetch.publish(True)
           
        
    def fetch(self, msg):
        if msg.data:
            if (self.flag_data_collected == True) and (self.flag_alpha_calculated == True):
                rospy.loginfo("Data collection done. Fetching data..")

                #Fetch csi data
                subprocess.call(['bash', self.home_dir+'/Adversarial_Hyp/scripts/collect_csi.sh', 
                                self.robot_username,
                                self.robot_ip,
                                self.tx_node1_username,
                                self.tx_node1_ip,
                                self.tx_node2_username,
                                self.tx_node2_ip,
                                self.tx_node3_username,
                                self.tx_node3_ip,
                                self.tx_node4_username,
                                self.tx_node4_ip,
                                self.tx_node5_username,
                                self.tx_node5_ip,
                                self.tx_node6_username,
                                self.tx_node6_ip,
                                self.tx_node7_username,
                                self.tx_node7_ip,
                                self.tx_node8_username,
                                self.tx_node8_ip,
                                self.tx_node9_username,
                                self.tx_node9_ip,
                                self.tx_node10_username,
                                self.tx_node10_ip,
                                self.tx_node11_username,
                                self.tx_node11_ip,
                                self.tx_node12_username,
                                self.tx_node12_ip])

                #wait for 2 seconds
                time.sleep(2)


                #publish on /verify csi topic
                #self.pub.publish(self.verify_csi_data)
                #rospy.loginfo("Passing data to WSR Toolbox for verification...")

                #time.sleep(10)
                self.flag_data_collected = False 
                self.flag_alpha_calculated = False
                self.pub_calculate_alpha.publish(True)
                self.pub_collection.publish(True)
                rospy.loginfo("Waiting for data collection and alpha calculation to be completed")
                
                
    def set_alpha_flag_true(self, msg):
        if msg.data:
            self.flag_alpha_calculated = True
            self.pub_fetch.publish(True)
            
                

if __name__ == '__main__':
    try:
        parser = argparse.ArgumentParser(description='Get the inputs.')
        parser.add_argument('--robot_username', type=str)
        parser.add_argument('--robot_ip', type=str)
        parser.add_argument('--tx1_username', type=str)
        parser.add_argument('--tx1_ip', type=str)
        parser.add_argument('--tx2_username', type=str)
        parser.add_argument('--tx2_ip', type=str)
        parser.add_argument('--tx3_username', type=str)
        parser.add_argument('--tx3_ip', type=str)
        parser.add_argument('--tx4_username', type=str)
        parser.add_argument('--tx4_ip', type=str)
        parser.add_argument('--tx5_username', type=str)
        parser.add_argument('--tx5_ip', type=str)
        parser.add_argument('--tx6_username', type=str)
        parser.add_argument('--tx6_ip', type=str)
        parser.add_argument('--tx7_username', type=str)
        parser.add_argument('--tx7_ip', type=str)
        parser.add_argument('--tx8_username', type=str)
        parser.add_argument('--tx8_ip', type=str)
        parser.add_argument('--tx9_username', type=str)
        parser.add_argument('--tx9_ip', type=str)
        parser.add_argument('--tx10_username', type=str)
        parser.add_argument('--tx10_ip', type=str)
        parser.add_argument('--tx11_username', type=str)
        parser.add_argument('--tx11_ip', type=str)
        parser.add_argument('--tx12_username', type=str)
        parser.add_argument('--tx12_ip', type=str)
        parser.add_argument('--num_tx_robots', type=str)
        parser.add_argument('--ts', type=int)
        args = parser.parse_args()
        CSI_Tester(args.robot_username, args.robot_ip, 
                   args.tx1_username, args.tx1_ip,
                   args.tx2_username, args.tx2_ip,
                   args.tx3_username, args.tx3_ip,
                   args.tx4_username, args.tx4_ip,
                   args.tx5_username, args.tx5_ip,
                   args.tx6_username, args.tx6_ip,
                   args.tx7_username, args.tx7_ip,
                   args.tx8_username, args.tx8_ip,
                   args.tx9_username, args.tx9_ip,
                   args.tx10_username, args.tx10_ip,
                   args.tx11_username, args.tx11_ip,
                   args.tx12_username, args.tx12_ip,
                   args.num_tx_robots, args.ts)
    except rospy.ROSInterruptException:
        pass
