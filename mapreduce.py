#mapper.property
#!/usr/bin/env python3

import sys
import re

for line in sys.stdin:

    words = re.findall(r'\b\w+\b', line.lower())

    for word in words:
        print(f"{word}\t1")
        
        
#reducer.py
#index
Query No.	Operation
1	Top 5 Least Frequent Words
2	Top 5 Most Frequent Words
3	Most Frequent Word Only
4	Least Frequent Word Only
5	Top N Most Frequent Words
6	Top N Least Frequent Words
7	Total Word Count

#1	Top 5 Least Frequent Words
   
#!/usr/bin/env python3

import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

least_frequent = sorted(word_count.items(),
                        key=lambda x: (x[1], x[0]))[:5]

for word, count in least_frequent:
    print(f"{word}\t{count}")
    
#2	Top 5 Most Frequent Words
#!/usr/bin/env python3

import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

most_frequent = sorted(word_count.items(),
                       key=lambda x: (-x[1], x[0]))[:5]

for word, count in most_frequent:
    print(f"{word}\t{count}")
    
#3	Most Frequent Word Only
#!/usr/bin/env python3

import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

most_frequent = max(word_count.items(),
                    key=lambda x: x[1])

print(f"{most_frequent[0]}\t{most_frequent[1]}")

#4	Least Frequent Word Only
#!/usr/bin/env python3

import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

least_frequent = min(word_count.items(),
                     key=lambda x: x[1])

print(f"{least_frequent[0]}\t{least_frequent[1]}")

#5	Top N Most Frequent Words
#!/usr/bin/env python3

import sys
from collections import defaultdict

N = 3

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

most_frequent = sorted(word_count.items(),
                       key=lambda x: (-x[1], x[0]))[:N]

for word, count in most_frequent:
    print(f"{word}\t{count}")
    
#6	Top N Least Frequent Words
#!/usr/bin/env python3

#!/usr/bin/env python3

import sys
from collections import defaultdict

N = 3

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

least_frequent = sorted(word_count.items(),
                        key=lambda x: (x[1], x[0]))[:N]

for word, count in least_frequent:
    print(f"{word}\t{count}")
    
#7	Total Word Count
#!/usr/bin/env python3

import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    word, count = line.strip().split("\t")
    word_count[word] += int(count)

for word, count in word_count.items():
    print(f"{word}\t{count}")
  
