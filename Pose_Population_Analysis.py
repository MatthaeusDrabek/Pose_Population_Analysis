#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 17:02:23 2020

@author: drabek
"""
import math
import numpy 
import statistics
import argparse
import re
import time
import tarfile
import os
class Pseudo_MM():
	def __init__(self):
		self.cluster_list = []
		
##########################################################
	def Read_Input(self, input_name):
		input_read = open(input_name, 'r')
		
class PPA():
	def __init__(self):
		self.X_Parameter = []
		self.Y_Parameter = []
		self.Z_Parameter = []
		self.GRID_Dict = []
		self.GRID_Points = []
		self.Sum_List = []
		self.Set_List = set()
###########################################################
	def Read_Input(self, input_name):
		input_read = open(input_name, 'r')
		x = 0
		grid_dict = {}
		z_axis = 0
		y_axis = 0
		for line in input_read:
			if x < 6:
				if x == 3:
					header = line.rstrip('\n')
					header = header.split()
					for y in range(3):
						self.Z_Parameter.append(header[y])
						self.Y_Parameter.append(header[y+3])
						self.X_Parameter.append(header[y+6])
				if x == 4:
					header = line.rstrip('\n')
					header = header.split()
					self.Z_Parameter.append(header[0])
					self.Z_Parameter.append(header[3])
					self.Y_Parameter.append(header[1])
					self.Y_Parameter.append(header[4])
					self.X_Parameter.append(header[2])
					self.X_Parameter.append(header[5])
				x+=1
			else:
				line = line.rstrip('\n')
				line = line.split()
				if len(line) == 1:
					grid_dict[line[0]] = [[]]
				else:
					line = [float(x) for x in line]
					grid_dict[str(z_axis)][y_axis].extend(line)
					if len(grid_dict[str(z_axis)][y_axis]) == int(self.X_Parameter[0]) and not\
						len(grid_dict[str(z_axis)]) == int(self.Y_Parameter[0]):
						y_axis += 1
						grid_dict[str(z_axis)].append([]) # append y+ list
					if len(grid_dict[str(z_axis)]) == int(self.Y_Parameter[0]) and len(grid_dict[str(z_axis)][y_axis]) == int(self.X_Parameter[0]):
						y_axis = 0
						z_axis += 1
		self.GRID_Points.append(grid_dict)
		input_read.close()
		return()
############################################################
	def Read_Input_set(self):
		for i in range(0,2001):
			self.Set_List.add("frame{}".format(i))
		return()
############################################################
	def Read_Input_gzip(self, input_name, set_input):
		list_test = []
		input_read = tarfile.open(input_name, mode = 'r:gz')
		for line in input_read.getmembers():
			if line:
				if input_read.extractfile(line):
					print(line)
					y = input_read.extractfile(line)
					#print(input_read.extractfile(line))
					for i in y:
						print(i)
				#list_test.append(line.name)
				#print(list_test)
				#re_match = re.search('frame([0-9]*)', line.name)
				#print(re_match.group(1))
			#if input_read.extractfile(line):
			#	list_test.append(input_read.extractfile(line))
		#print(list_test)
		#for x in range(len(t)):
	#		y = input_read.extractfile(t[x])
	#		print(y)
			#for line in y:
			#	print(line)
		#print(r)
		return()
############################################################
	def Common_Function(self,x):
		count = 0
		for a in x:
			if a != 0:
				count +=1
		y = count/len(x)
		return(round(y*math.sqrt(sum(x**2)), 5))
############################################################
#	def PPA_Figures(self, x):
#		if 0 in x:
#			if x[0] and x[1] == 0:
#				return(0)
#			elif x[0] == 0:
#				return(1)
#			elif x[1] == 0:
#				return(2)
#		else:
#			rho = round(math.sqrt(abs((x[0]**2)-x[1]**2)),5)
#			rho_transformed = (4*math.exp(-(numpy.log((3+math.sqrt(5))/2)/6)*rho))/(1+math.exp(-(numpy.log((3+math.sqrt(5))/2)/6)*rho))**2
#			if rho_transformed 1:
#				return(10)
#			elif round(rho_transformed,2) in range(0.90, 0.99,0.01):
#				return(15)
#			elif round(rho_transformed,2) in range(0.80, 0.89,0.01):
#				return(20)
#			elif round(rho_transformed,2) in range(0.70, 0.79,0.01):
#				return(25)
#			elif round(rho_transformed,2) in range(0.60, 0.69,0.01):
#				return(30)
#			elif round(rho_transformed,2) in range(0.50, 0.59,0.01):
#				return(35)
#			elif round(rho_transformed,2) in range(0.40, 0.49,0.01):
#				return(40)
#			elif round(rho_transformed,2) in range(0.30, 0.39,0.01):
#				return(45)
#			elif round(rho_transformed,2) in range(0.20, 0.29,0.01):
#				return(50)
#			elif round(rho_transformed,2) in range(0.10, 0.19,0.01):
#				return(55)
#			elif round(rho_transformed,2) in range(0.01, 0.09,0.01):
#				return(60)
#		return()
############################################################
	def Differnce_All_Function(self,x):
		return(round(math.sqrt(abs((x[0]**2)-sum(x[1:])**2))),5)
############################################################
	def Difference_2_Function(self,x):
		return(round(x[0]- sum(x[1]), 5))
############################################################
	def Volumetric_and_Density_Similarity(self,x):
		rho_transformed = 0
		zero_value = 0
		total_counter = 0
		common_counter = 0
		#print(x)
		for entry in x:
			if entry == 0:
				zero_value += 1
		if zero_value < len(x) - 1:
			#print('Values: {} {}'.format(x[0]**2, x[1]**2))
			#rho = round(math.sqrt(abs((x[0]**2)-sum(x[1:])**2)),5)
			rho = round(math.sqrt(abs((x[0]**2)-x[1]**2)),5)
			#print('RHO {}'.format(rho))
			rho_transformed = (4*math.exp(-(numpy.log((3+math.sqrt(5))/2)/6)*rho))/(1+math.exp(-(numpy.log((3+math.sqrt(5))/2)/6)*rho))**2#((4*math.exp(-(3+math.sqrt(5))/2*rho)/(1+math.exp(-(3+math.sqrt(5))/2*rho))**2))
			#print('RHO_TRANS {}'.format(rho_transformed))
			#rho_similiarity_mean = statistics.mean(rho_transformed)
			#####################################################
			common_counter = len(x)-zero_value
			total_counter = len(x)-zero_value
		else:
			rho_transformed = 'X'
		if zero_value < len(x):
			total_counter = len(x)-zero_value
		#print('common_counter {} and total_counter {}'.format(common_counter, total_counter))
		return([rho_transformed, common_counter, total_counter])
############################################################
	def Format_and_Transform_Volume(self):
		grid_dict = {}
		grid_value = []
		volume_density = []
		volume_similarity = []
		volume_common = []
		volume_total = []
		density_similarity = []
		number_list = []
		count_1 = 0
		count_10 = 0
		count_100 = 0
		count_1000 = 0
		for z_value in range(0,len(self.GRID_Points[0])-1):
			grid_dict[str(z_value)] = []
			for y_value in range(len(self.GRID_Points[0][str(z_value)])):
				#print('GRID: {}'.format(self.GRID_Points[z_value][str(y_value)][x_value]))
				for dicts in range(len(self.GRID_Points)):
					#print(self.GRID_Points[dicts][str(z_value)][y_value])
					grid_value.append(self.GRID_Points[dicts][str(z_value)][y_value])
		###################################################################################################################
				if args.method == 'Common':
					grid_dict[str(z_value)].append([self.Common_Function(numpy.array(x)) for x in zip(*grid_value)])
		###################################################################################################################
				if args.method == 'Difference2':
					grid_dict[str(z_value)].append([self.Difference_2_Function(numpy.array(x)) for x in zip(*grid_value)])
		###################################################################################################################
				if args.method == 'Differenceall':
					grid_dict[str(z_value)].append([self.Differnce_All_Function(numpy.array(x)) for x in zip(*grid_value)])
		###################################################################################################################
				if args.method == 'Similarity':
					for x in zip(*grid_value):
						volume_density.append(self.Volumetric_and_Density_Similarity(numpy.array(x)))
		###################################################################################################################
				if args.method == 'FrameAdding':
					grid_dict[str(z_value)].append([sum(x) for x in zip(*grid_value)])
		###################################################################################################################
#				if args.method == 'PPA_Figure':
#					grid_dict[str(z_value)].append([self.PPA_Figures(numpy.array(x)) for x in zip(*grid_value)])
		###################################################################################################################
				grid_value = []
		###################################################################################################################
		if args.method == 'Similarity':
			for x in volume_density:
				#print(x[0])
				if not x[0] == 'X':
					#print(x[0])
					density_similarity.append(x[0])
				volume_common.append(x[1])
				volume_total.append(x[2])
			print('volume_common: {} and volume_total: {}'.format(sum(volume_common), sum(volume_total)))
			density_similarity = statistics.mean(density_similarity)
			volume_similarity = sum(volume_common)/sum(volume_total)
			similarity = density_similarity * volume_similarity
			print('density_similarity: {:.5f} * volume_similarity {:.5f} = similarity {:.5f}'.format(density_similarity, volume_similarity, similarity))
		###############################################################
		self.GRID_Dict = grid_dict
		return()
#############################################################
	def Mean_and_StDev(self, grid_input):
		non_zero_value_list = []
		grid_value = []
		grid_dict = {}
		for z_value in range(0,len(self.GRID_Points[0])-1):
			grid_dict[str(z_value)] = []
			for y_value in range(len(self.GRID_Points[0][str(z_value)])):
				#print('GRID: {}'.format(self.GRID_Points[z_value][str(y_value)][x_value]))
				for dicts in range(len(self.GRID_Points)):
					#print(self.GRID_Points[dicts][str(z_value)][y_value])
					grid_value.append(self.GRID_Points[dicts][str(z_value)][y_value])
		for non_zero_value in grid_value:
			for non_zero_value_2 in non_zero_value:
				if non_zero_value_2 != 0:
					print(non_zero_value_2)
					non_zero_value_list.append(non_zero_value_2)
		mean_grid_value = statistics.mean(non_zero_value_list)
		stdev_grid_value = statistics.stdev(non_zero_value_list)
		print('The mean of the density is: {} +- {}'.format(mean_grid_value, stdev_grid_value))  
		return()
#############################################################
	def Output_Write(self):
		x_counter = 0
		y_counter = 0
		output_name = open(args.write_output, 'w')
		output_name.write('\n'.format())
		output_name.write('       1\n'.format())
		output_name.write('GRID_0001\n'.format())
		output_name.write('     {}     {}      {}     {}     {}      {}     {}     {}      {} \n'\
		.format(self.Z_Parameter[0], self.Z_Parameter[1], self.Z_Parameter[2],self.Y_Parameter[0], self.Y_Parameter[1],\
		self.Y_Parameter[2], self.X_Parameter[0], self.X_Parameter[1], self.X_Parameter[2]))
		output_name.write('    {}    {}    {}    {}    {}    {} \n'.format(self.Z_Parameter[3], self.Y_Parameter[3],\
		self.X_Parameter[3], self.Z_Parameter[4], self.Y_Parameter[4], self.X_Parameter[4]))
		output_name.write('ZYX\n'.format())
		for z_keys in self.GRID_Dict.keys():
			output_name.write('       {}\n'.format(int(z_keys)))
			for y_value in range(len(self.GRID_Dict[str(z_keys)])):
				for x_value in range(len(self.GRID_Dict[str(z_keys)][y_value])):
					if re.match('[0-9][0-9]\.([\d])+', str(round(self.GRID_Dict[str(z_keys)][y_value][x_value], 5))):
						density_value  = '{:.4f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					elif re.match('[0-9][0-9][0-9]\.([\d])+', str(round(self.GRID_Dict[str(z_keys)][y_value][x_value], 5))):
						density_value  = '{:.3f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					elif re.match('[0-9][0-9][0-9][0-9]\.([\d])+', str(round(self.GRID_Dict[str(z_keys)][y_value][x_value], 5))):
						density_value  = '{:.2f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					elif re.match('[0-9][0-9][0-9][0-9][0-9]\.([\d])+', str(round(self.GRID_Dict[str(z_keys)][y_value][x_value], 5))):
						density_value  = '{:.1f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					elif len(str(self.GRID_Dict[str(z_keys)][y_value][x_value])) >  7:
						density_value  = '{:.0f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					elif len(str(self.GRID_Dict[str(z_keys)][y_value][x_value])) >  8:
						density_value  = '{:.0f}'.format(999999)
					else:
						density_value  = '{:.5f}'.format(self.GRID_Dict[str(z_keys)][y_value][x_value])
					if x_counter < 5 and not x_value == int(self.X_Parameter[0])-1:
						output_name.write("     {}{}".format(density_value, ''))
						x_counter += 1
					else:
						output_name.write("     {} {}".format(density_value, '\n'))
						x_counter = 0
		output_name.write('       {}\n'.format(int(-9999)))
		output_name.close()
		return()
####################################################################################################
	def Sphere_Builder(self, center, r):
		z = center[0]
		y = center[1]
		x = center[2]
		x_counter = 0
		res = 10/100
		density = '10.00000'
		radius = x + r
		output_name = open(args.write_output, 'w')
		output_name.write('\n'.format())
		output_name.write('       1\n'.format())
		output_name.write('GRID_0001\n'.format())
		output_name.write('     {}     {}      {}     {}     {}      {}     {}     {}      {} \n'\
		.format(100, -50, 49, 100, -50,\
		49, 100, -50, 49))
		output_name.write('    {}    {}    {}    {}    {}    {} \n'.format('10.00000', '10.00000',\
		'10.00000', '90.00000', '90.00000', '90.00000'))
		output_name.write('ZYX\n'.format())
		for z_value in range(100):
			output_name.write('       {}\n'.format(int(z_value)))
			for y_value in range(100):
				for x_value in range(100):
					if x_counter < 5 and not x_value == int(100)-1:
						print(range(int(z-(r*2/res)), int(z+(r*2/res))))
						if z_value in range(int(z-(r*2/res)), int(z+(r*2/res))) and y_value in range(int(y-(r*2/res)), int(y+(r*2/res))) and x_value in range(int(x-(r*2/res)), int(x+(r*2/res))):
							output_name.write("     {}{}".format(str(density), ''))
						else:
							output_name.write("     {}{}".format('0.00000', ''))
						x_counter += 1
					else:
						if z_value in range(int(z-(r*2/res)), int(z+(r*2/res))) and y_value in range(int(y-(r*2/res)), int(y+(r*2/res))) and x_value in range(int(x-(r*2/res)), int(x+(r*2/res))):
							output_name.write("     {}{}".format(str(density), '\n'))
						else:
							output_name.write("     {}{}".format(str('0.00000'), '\n'))
						x_counter = 0
		output_name.write('       {}\n'.format(int(-9999)))
		output_name.close()
		return()
####################################################################################################
class LoadFromFile(argparse.Action):
	def __call__ (self, parser, namespace, values, option_string = None):
		with values as f:
			parser.parse_args(f.read().split(), namespace)
		return()
	################################################################################################
 ### define Argeparse ##############################################################################
parser = argparse.ArgumentParser(description='Evaluating Volumetric Poses')
####################################################################################################
parser.add_argument('--input1', '-i1', type = str, dest = 'read_input1', help = 'name of the input file1')
parser.add_argument('--input2', '-i2', type = str, dest = 'read_input2', help = 'name of the input file2')
parser.add_argument('--input_frame_list', '-if', type = str, default = None, dest = 'input_frame')
parser.add_argument('--frames', '-f', type = int, dest = 'frame_number', default = 2000) 
parser.add_argument('--output', '-o', type = str, dest = 'write_output', help = 'Output Name')
parser.add_argument('--method', '-m', type = str, dest = 'method',choices = ['Common', 'Difference2', 'Differenceall',\
														'Similarity', 'FrameAdding', 'Mean', 'Script_Test'], help = 'Choose a Method')
parser.add_argument('--name_residue', '-nres', type = str, dest = 'name_residue')
parser.add_argument('--name_ligand', '-nlig', type = str, dest = 'name_ligand')
parser.add_argument('--name_effector', '-nef', type = str, dest = 'name_effector')
parser.add_argument('--ligand_align','-la', dest = 'ligand_align', help = 'If you want to align Ligands together')
####################################################################################################
args = parser.parse_args()
#args.write_output = 'test.grid'
#args.read_input1 = 'framedata.tar.gz'
#args.read_input2 = 'test2.grid'
#args.method = 'FrameAdding'
####################################################################################################
if __name__ == '__main__':
	t0 = time.time()
	test = PPA()
#	if args.method == 'FrameAdding':
#		test.Read_Input_set()
	if args.method == 'FrameAdding':
###########################################################
		n = [x*50  for x in range(1,41)] 
		for x in range(1,2001):
			print('frame{}'.format(x))
			if x in n:
				if args.ligand_align:
					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector, args.ligand_align))
				else:
					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector))
				test.Format_and_Transform_Volume()
				if args.ligand_align:
					args.write_output = 'grid_{}_{}_{}_M3AR_{}_frame{}.grid'.format(args.name_residue, args.name_ligand, args.ligand_align, args.name_effector, x)
				else:
					args.write_output = 'grid_{}_{}_M3AR_{}_frame{}.grid'.format(args.name_residue, args.name_ligand, args.name_effector, x)
				test.Output_Write()
				test.GRID_Dict = []
				test.GRID_Points = []
			else:
				if args.ligand_align:
					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector, args.ligand_align))
				else:
					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector))
		t1= time.time()
		print('Time: {:.2g} seconds'.format(t1-t0))
############################################################
#		n = [x*500  for x in range(1,5)] 
#		for x in range(25,2001,25):
#			print('frame{}'.format(x))
#			if x in n:
#				if args.ligand_align:
#					test.Read_Input('grid_{}_{}_M3AR_{}_{}.grid'.format(args.name_residue, args.name_ligand, args.name_effector, args.ligand_align))
#				else:
#					test.Read_Input('grid_{}_{}_M3AR_{}_frame{}.grid'.format(args.name_residue, args.name_ligand, args.name_effector,x))
#				test.Format_and_Transform_Volume()
#				if args.ligand_align:
#					args.write_output = 'grid_{}_{}_{}_M3AR_{}_frame{}2.grid'.format(args.name_residue, args.name_ligand, args.ligand_align, args.name_effector, x)
#				else:
#					args.write_output = 'grid_{}_{}_M3AR_{}_frame{}2.grid'.format(args.name_residue, args.name_ligand, args.name_effector, x)
#				test.Output_Write()
#				test.GRID_Dict = []
#				test.GRID_Points = []
#			else:
#				if args.ligand_align:
#					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector, args.ligand_align))
#				else:
#					test.Read_Input('frame{}/grid_{}_{}_M3AR_{}.grid'.format(x, args.name_residue, args.name_ligand, args.name_effector))
#		t1= time.time()
#		print('Time: {:.2g} seconds'.format(t1-t0))
#############################################################
		for x in range(50,2001,50):
			print('frame{}'.format(x))
			if args.ligand_align:
				test.Read_Input('grid_{}_{}_{}_M3AR_{}_frame{}.grid'.format(args.name_residue, args.name_ligand, args.ligand_align, args.name_effector, x))
			else:
				test.Read_Input('grid_{}_{}_M3AR_{}_frame{}.grid'.format(args.name_residue, args.name_ligand, args.name_effector, x))
		test.Format_and_Transform_Volume()
		if args.ligand_align:
			args.write_output = 'grid_{}_{}_{}_M3AR_{}.grid'.format(args.name_residue, args.name_ligand, args.ligand_align, args.name_effector)
		else:
			args.write_output = 'grid_{}_{}_M3AR_{}.grid'.format(args.name_residue, args.name_ligand, args.name_effector)
		test.Output_Write()
		t2= time.time()
		print('Time: {:.2g} seconds'.format(t2-t1))
		os.system('spd-say "your program has finished"')
	if args.method == 'Similarity':
		test.Read_Input(args.read_input1)
		test.Read_Input(args.read_input2)
		test.Format_and_Transform_Volume()
	if args.method == 'Test':
		test.Read_Input_gzip('framedata.tar.gz')
	if args.method == 'Script_Test':
		test.Sphere_Builder([50,50,50], 0.25)
 ####################################################################################################
	if args.method == 'Mean':
		test.Read_Input(args.read_input1)
		test.Mean_and_StDev(test.GRID_Points)