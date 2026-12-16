sort aoc01.txt | uniq -c | sort    | tail -3 | awk '{print $2}' | xargs | sed 's/ /\*/g' | bc
sort aoc01.txt | uniq -c | sort -r | tail -3 | awk '{print $2}' | xargs | sed 's/ /\*/g' | bc 
