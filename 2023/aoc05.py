#!/usr/bin/env python3
from pathlib import Path
def datafilename():
  mypath = Path(__file__)
  txtpath = mypath.with_suffix('.txt')
  return txtpath

def readfile():
  data = []
  datafile = datafilename()
  source, destination = 'unset', 'unset'
  with open(datafile, 'r') as file:
    for line in file:
      if 'seeds:' in line:
        #print(f"seeds: {line.split(':')[1].split()}")
        data.append({'seeds': line.split(':')[1].split()})
      elif 'map:' in line:
        #print(f"{line.split()[0].split('-to-')}")
        source, destination = line.split()[0].split('-to-')
      elif '\n' == line:
        if  not (source, destination) == ('unset', 'unset'):
          a['source'] = source
          a['destination'] = destination
          data.append(a)
        a = {'ranges': []}
        #pass
        #print(f"empty line, source is {source} - dest is {destination}")
      else: # numbers...
        dststart, srcstart, length = list(map(int, line.split()))
        srcrange = range(srcstart, srcstart+length)
        dstrange = range(dststart, dststart+length)
        a['ranges'].append({'source': srcrange, 'destination': dstrange})
        #print(dststart, srcstart, length)
        #pass

  return data

print(readfile())
