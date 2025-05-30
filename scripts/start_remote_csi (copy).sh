#!/bin/bash
#$1 = remote rx1 username
#$2 = remote rx1 IP
#$3 = number of robots
#$4 = remote tx1 username
#$5 = remote tx1 IP
#$6 = remote tx2 username
#$7 = remote tx2 IP
#$8 = remote tx3 username
#$9 = remote tx3 IP
#$10 = remote tx4 username
#$11 = remote tx4 IP
#$12 = remote tx5 username
#$13 = remote tx5 IP
#$14 = remote tx6 username
#$15 = remote tx6 IP
#$16 = remote tx7 username
#$17 = remote tx7 IP
#$18 = remote tx8 username
#$19 = remote tx8 IP
#$20 = remote tx9 username
#$21 = remote tx9 IP
#$22 = remote tx10 username
#$23 = remote tx10 IP
#$24 = remote tx11 username
#$25 = remote tx11 IP
#$26 = remote tx12 username
#$27 = remote tx12 IP


#FOR TX-Node
#bot_dir="/home/$5/catkin_ws/src"
ssh $4@$5 "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx1" &
ssh $6@$7 "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx2" &
ssh $8@$9 "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx3" &
ssh ${10}@${11} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx4" &
ssh ${12}@${13} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx5" &
ssh ${14}@${15} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx6" &
ssh ${16}@${17} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx7" &
ssh ${18}@${19} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx8" &
ssh ${20}@${21} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx9" &
ssh ${22}@${23} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx10" &
ssh ${24}@${25} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx11" &
ssh ${26}@${27} "bash ~/Adversarial_Hyp/scripts/start_csi_logging.sh tx12" &

#FOR RX-ROBOT
#bot_dir="/home/$2/catkin_ws/src"
ssh $1@$2 "bash -l ~/Adversarial_Hyp/scripts/start_csi.sh rx1 $3" & 


