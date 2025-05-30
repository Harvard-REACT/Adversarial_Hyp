#!/bin/bash

#$1 = remote rx1 username
#$2 = remote rx1 IP
#$3 = remote tx1 username
#$4 = remote tx1 IP
#$5 = remote tx2 username
#$6 = remote tx2 IP
#$7 = remote tx3 username
#$8 = remote tx3 IP
#$9 = remote tx4 username
#$10 = remote tx4 IP
#$11 = remote tx5 username
#$12 = remote tx5 IP
#$13 = remote tx6 username
#$14 = remote tx6 IP
#$15 = remote tx7 username
#$16 = remote tx7 IP
#$17 = remote tx8 username
#$18 = remote tx8 IP
#$19 = remote tx9 username
#$20 = remote tx9 IP
#$21 = remote tx10 username
#$22 = remote tx10 IP
#$23 = remote tx11 username
#$24 = remote tx11 IP
#$25 = remote tx12 username
#$26 = remote tx12 IP


dir_path="${HOME}/Adversarial_Hyp/data"

#Remove old data
rm -rf $dir_path/csi_rx1.dat
#rm -rf $dir_path/csi_tx1.dat
#rm -rf $dir_path/csi_tx2.dat
#rm -rf $dir_path/csi_tx3.dat
#rm -rf $dir_path/csi_tx4.dat
#rm -rf $dir_path/csi_tx5.dat
#rm -rf $dir_path/csi_tx6.dat
#rm -rf $dir_path/csi_tx7.dat
#rm -rf $dir_path/csi_tx8.dat
#rm -rf $dir_path/csi_tx9.dat
#rm -rf $dir_path/csi_tx10.dat
#rm -rf $dir_path/csi_tx11.dat
#rm -rf $dir_path/csi_tx12.dat
rm -rf $dir_path/rx_traj.csv

#Get data from TX Robot
#scp -r $3@$4:~/Adversarial_Hyp/data/csi_tx1.dat $dir_path/ &
#scp -r $5@$6:~/Adversarial_Hyp/data/csi_tx2.dat $dir_path/ &
#scp -r $7@$8:~/Adversarial_Hyp/data/csi_tx3.dat $dir_path/ &
#scp -r $9@${10}:~/Adversarial_Hyp/data/csi_tx4.dat $dir_path/ &
#scp -r ${11}@${12}:~/Adversarial_Hyp/data/csi_tx5.dat $dir_path/ &
#scp -r ${13}@${14}:~/Adversarial_Hyp/data/csi_tx6.dat $dir_path/ &
#scp -r ${15}@${16}:~/Adversarial_Hyp/data/csi_tx7.dat $dir_path/ &
#scp -r ${17}@${18}:~/Adversarial_Hyp/data/csi_tx8.dat $dir_path/ &
#scp -r ${19}@${20}:~/Adversarial_Hyp/data/csi_tx9.dat $dir_path/ &
#scp -r ${21}@${22}:~/Adversarial_Hyp/data/csi_tx10.dat $dir_path/ &
#scp -r ${23}@${24}:~/Adversarial_Hyp/data/csi_tx11.dat $dir_path/ &
#scp -r ${25}@${26}:~/Adversarial_Hyp/data/csi_tx12.dat $dir_path/ &

#Get data from RX SAR Robot
scp -r $1@$2:~/Adversarial_Hyp/data/csi_rx1.dat $dir_path/ &
scp -r $1@$2:~/Adversarial_Hyp/data/rx_traj.csv $dir_path/
#Get data from OptiTrack data from Local Machine?
#scp -r $1@$2: ~/Adversarial_Hyp/data/rx_traj.csv

sleep 1

#Store as backup with timestamp
echo 'Copying file to back up folder'
timestamp=$(date "+%Y-%m-%d_%H%M%S")
cp $dir_path/csi_rx1.dat $dir_path/backup_data/csi_rx1_$timestamp.dat
#cp $dir_path/csi_tx1.dat $dir_path/backup_data/csi_tx1_$timestamp.dat
#cp $dir_path/csi_tx2.dat $dir_path/backup_data/csi_tx2_$timestamp.dat
#cp $dir_path/csi_tx3.dat $dir_path/backup_data/csi_tx3_$timestamp.dat
#cp $dir_path/csi_tx4.dat $dir_path/backup_data/csi_tx4_$timestamp.dat
#cp $dir_path/csi_tx5.dat $dir_path/backup_data/csi_tx5_$timestamp.dat
#cp $dir_path/csi_tx6.dat $dir_path/backup_data/csi_tx6_$timestamp.dat
#cp $dir_path/csi_tx7.dat $dir_path/backup_data/csi_tx7_$timestamp.dat
#cp $dir_path/csi_tx8.dat $dir_path/backup_data/csi_tx8_$timestamp.dat
#cp $dir_path/csi_tx9.dat $dir_path/backup_data/csi_tx9_$timestamp.dat
#cp $dir_path/csi_tx10.dat $dir_path/backup_data/csi_tx10_$timestamp.dat
#cp $dir_path/csi_tx11.dat $dir_path/backup_data/csi_tx11_$timestamp.dat
#cp $dir_path/csi_tx12.dat $dir_path/backup_data/csi_tx12_$timestamp.dat
cp $dir_path/rx_traj.csv $dir_path/backup_data/rx_traj_${timestamp}_.csv
#cp $dir_path/traj/tx1_trajectory.csv $dir_path/traj_backup_data/tx1_trajectory_${timestamp}_.csv
#cp $dir_path/traj/tx2_trajectory.csv $dir_path/traj_backup_data/tx2_trajectory_${timestamp}_.csv
#cp $dir_path/traj/tx3_trajectory.csv $dir_path/traj_backup_data/tx3_trajectory_${timestamp}_.csv
