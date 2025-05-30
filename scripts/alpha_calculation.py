#!/usr/bin/env python
import argparse
import json

import wsr_module # type: ignore

import numpy as np
import scipy.stats as stats # type: ignore
import matplotlib.pyplot as plt

from typing import TypedDict, Dict, List


class TxAOA(TypedDict):
    var: float
    azimuth: float
    elevation: float
    num_top_peaks: int

def calculate_alpha(config_fn: str, d_type: str):
    module = wsr_module.PyWSR_Module(config_fn, d_type)  # type: ignore  
    aoa_toolbox = module.AOA_profile() # type: ignore
    tx_aoa_dict: Dict[str, TxAOA] = {}

    print(aoa_toolbox) # type: ignore

    for key, val in aoa_toolbox.items(): # type: ignore
        tx_values: TxAOA = {
            "var": val[0][0],
            "azimuth": val[1],
            "elevation": val[2],
            "num_top_peaks": val[3][0]
        }
        tx_aoa_dict[key.decode("utf-8")] = tx_values # type: ignore

    all_robot_ids = get_robot_ids(config_fn)

    return calculate_alpha_helper(tx_aoa_dict, all_robot_ids)

def get_robot_ids(config_fn: str):
    robot_ids: List[str] = []
    with open(config_fn, 'r') as f:
        config_dict = json.load(f)
    
    for key in config_dict["input_TX_channel_csi_fn"]["value"]:
        robot_ids.append(key)
    return robot_ids

def calculate_alpha_helper(tx_aoa_dict: Dict[str, TxAOA], robot_ids: List[str], dummy_mean: float = 0.5, min_num_peaks: int = 3, var_phi: float = 0.25, var_theta: float = 0.25):
    azimuth_data: List[float] = []
    elevation_data: List[float] = []
    parsed_robot_ids: List[str] = []

    peaks = 10
    for robot_id, val in tx_aoa_dict.items():
        if int(val["num_top_peaks"]) < peaks:
            peaks = int(val["num_top_peaks"])
    min_num_peaks = max(min_num_peaks, peaks)

    for robot_id, val in tx_aoa_dict.items():
        azimuth_data.append(sorted(val["azimuth"][0 : min_num_peaks])) # type: ignore
        elevation_data.append(sorted(val["elevation"][0 : min_num_peaks])) # type: ignore
        parsed_robot_ids.append(robot_id) 
    
    num_robots = len(parsed_robot_ids)
    similarity_mat = np.zeros((num_robots, num_robots))
    
    azimuth_data_arr = np.array(azimuth_data)
    elevation_data_arr = np.array(elevation_data)
    # This implementation depends on the order of robots in data. 
    for i in range(num_robots):
        i_azimuth = np.deg2rad(azimuth_data_arr[i])
        i_elevation = np.deg2rad(elevation_data_arr[i])
        for j in range(i + 1, num_robots):
            j_azimuth = np.deg2rad(azimuth_data_arr[j])
            j_elevation = np.deg2rad(elevation_data_arr[j])

            azimuth_pdfs = stats.norm.pdf(i_azimuth - j_azimuth, 0, 2 * var_phi) / stats.norm.pdf(0, 0, 2 * var_phi) # type: ignore 
            elevation_pdfs = stats.norm.pdf(i_elevation - j_elevation, 0, 2 * var_theta) / stats.norm.pdf(0, 0, 2 * var_theta) # type: ignore
            similarity_measure = np.prod(azimuth_pdfs) * np.prod(elevation_pdfs) # type: ignore
            similarity_mat[i, j] = similarity_measure
            similarity_mat[j, i] = similarity_measure

    alpha_values: list[float] = list(np.prod(1 - similarity_mat, axis = 1)) # type: ignore

    for robot_id in robot_ids:
        if robot_id not in parsed_robot_ids:
            parsed_robot_ids.append(robot_id)
            alpha_values.append(dummy_mean)

    alpha_values_sorted: List[float] = [x for _, x in sorted(zip(parsed_robot_ids, alpha_values))]
    
    for robot, alpha in zip(sorted(parsed_robot_ids), alpha_values_sorted):
        if alpha != dummy_mean:
            print(f"Robto {robot}: {alpha}") # don't touch, must be robto
    
    print(sorted(parsed_robot_ids))
    plt.imshow(similarity_mat) # type: ignore
    plt.show() # type: ignore

    return alpha_values_sorted

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config-fn")
    parser.add_argument("--d-type", default='gt')

    args = parser.parse_args()

    calculate_alpha(args.config_fn, args.d_type)