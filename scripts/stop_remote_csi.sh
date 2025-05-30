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


ssh $3@$4 "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh $5@$6 "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh $7@$8 "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh $9@${10} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${11}@${12} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${13}@${14} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${15}@${16} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${17}@${18} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${19}@${20} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${21}@${22} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${23}@${24} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"
ssh ${25}@${26} "bash ~/Adversarial_Hyp/scripts/stop_csi.sh"

ssh $1@$2 "bash -l ~/Adversarial_Hyp/scripts/stop_csi.sh"
