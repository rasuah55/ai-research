import json,random,collections
random.seed(4)
r=json.load(open('labelled.json'))
DROP='6b23b504e7b7 4094478d9ea6 016ee1b3fef6 642251e5b703 919dfa105c67 38f0753bf737 8f5e2ad55740 1d599510c235 eb87ede2f4d5 04668f3d3ebf 5f29502bce37'.split()
W='c22dc0aca595 3acc7f8bf035 7764efd3e397 ac6095748aba 7da51f1a5d5e 6ecf8883dc38 2b086dfcc0d4 38ebd351c600 b92fa3c1da8c 51c22bf40fe5 0f7b4dbaaf06 daafbbe81a2d 90e1c37aefe3 135932c7e6bb 5ab8f12f0479 bd2b458b8bc8 ec2597022dfd f384b28d7d4a 07223e9929d8 300fdc524a17 0a3db8e6efe5 0ba979c44776'.split()
def take(l,n):
    random.shuffle(l);per=collections.Counter();o=[]
    for x in l:
        if per[x['sess']]<2 and len(o)<n: per[x['sess']]+=1;o.append(x)
    return o
a=take([x for x in r if x['label']=='object' and x['id'] not in DROP],24);b=take([x for x in r if x['label']=='fine'],24)
for x in a: x['type']='world' if x['id'] in W else 'words'
for x in b: x['type']='none'
json.dump(a+b,open('cases.json','w'),ensure_ascii=False)
for x in b: print(x['id'],x['src'],x['turn'],x['nsteps'],'|',x['next'][:170].replace('\n',' '))
print(collections.Counter(x['type'] for x in a+b),collections.Counter(x['src'] for x in a),collections.Counter(x['src'] for x in b))
