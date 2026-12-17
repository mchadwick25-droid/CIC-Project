import sys,subprocess
d,prefix,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
out=subprocess.run([sys.executable,"listing.py",d,"voice"],capture_output=True,text=True).stdout.strip().split("\n")
pairs=[out[i]+"\n"+out[i+1] for i in range(0,len(out),2) if out[i]]
for k in range(0,len(pairs),n):
    p=f"lists/{prefix}_{k//n+1}.txt"; open(p,"w").write("\n".join(pairs[k:k+n])+"\n"); print(p,len(pairs[k:k+n]))
