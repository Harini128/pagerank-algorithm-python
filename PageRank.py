import random
import networkx as nx
import sys


if len(sys.argv) < 2:
    print("Usage: python PageRank.py <graph_file>")
    sys.exit(1)
    
fh = open(sys.argv[1], 'rb') 
G=nx.read_adjlist(fh,create_using=nx.DiGraph()) 
fh.close()


m = 0.15
steps = 20000000

nodes = list(G.nodes()) 
current = random.choice(nodes) 

visit_count = {}

for _ in range(steps):
    if current not in visit_count:
        visit_count[current] = 0 
    visit_count[current] += 1
     
    if random.random() < m:
        current = random.choice(nodes)
    else:
        # follow a random outgoing link
        neighbors = list(G.successors(current))
        if neighbors:
            current = random.choice(neighbors)
        else:
            current = random.choice(nodes) 

top10 = sorted(visit_count.items(), key=lambda x: x[1], reverse=True)[:10] 

print("Top 10 most visited nodes (Random Surfer):")
for node, count in top10:
    print(node, count)


m = 0.15
max_iterations = 100
change = 1e-6 #stop if ranks change very little
n = G.number_of_nodes()

x = {node: 1/n for node in G.nodes()} 

nodes = list(G.nodes())
dangling_nodes = [node for node in G.nodes() if G.out_degree(node) == 0] 

G_rev = G.reverse(copy=True) 

for iteration in range(max_iterations):
    x_new = {}

    dangling_sum = sum(x[node]for node in dangling_nodes) 

    for node in nodes:
        rank = m / n 

        rank += (1 - m) * dangling_sum / n 

        for backlink in G_rev.neighbors(node):
            rank += (1 - m) * x[backlink] / G.out_degree(backlink) 
        
        x_new[node] = rank 

    diff = sum(abs(x_new[node] - x[node]) for node in nodes) #total change between old and new ranks
    x = x_new
    if diff < change:
        print(f"Converged after {iteration+1} interations")
        break

top10_pr = sorted(x.items(), key=lambda item: item[1], reverse=True)[:10] 
print("Top 10 nodes by PagerRank:")
for node, rank in top10_pr:
    print(node, rank)
