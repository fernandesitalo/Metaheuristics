import requests
from tqdm import tqdm

url = 'http://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/pmed{}.txt'
filename = 'pmed{}.txt'
for i in tqdm(range(1,41)):
	text = requests.get(url.format(i)).text
	arq = open(filename.format(i),"w")
	arq.write(text)
	arq.close()
	
