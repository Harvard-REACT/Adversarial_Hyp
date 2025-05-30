import csv
import os

csvfile = open('test_traj.csv', 'w')
spamwriter = csv.writer(csvfile)
with open('rx_traj.csv') as csvfile:
     spamreader = csv.reader(csvfile)
     for row in spamreader:
	 spamwriter.writerow(row)
csvfile.close()
