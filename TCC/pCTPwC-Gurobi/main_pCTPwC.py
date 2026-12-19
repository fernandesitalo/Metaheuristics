from file_pCTPwC import *
from model_pCTPwC import *	

import sys

PREFIX_PATH = "base_formatada/"

def main():  
	
	param = sys.argv[1:]
	archive = param[0]
	r = int(param[1])
	pCTPwC = read_file_edges(PREFIX_PATH + archive, r)
	build_and_run_model_gurobi(pCTPwC)
	
if __name__ == "__main__":
    main()
