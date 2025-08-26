import statistics as s
import matplotlib.pyplot as plt
#File opening and Closing
f = open("timetable.log", "r")
data = list(f.readlines())
f.close()

print("No. Of Requests : ", len(data))
Endpoint = {}
HTTP = {}
Perf = {}
UI = set()
UserNumber = {}
total_timetables=0;AlgCount={}
for k in data:
    
    words = [w.encode("ascii","ignore").decode() for w in k.split()]
    #Algorithm Counting 
    if "Backtracking" in words:
        AlgCount["B"] = AlgCount.get("B", 0) + 1
        linenumber=data.index(k)
        next_line=data[linenumber+1]
        if "Generation Complete" in next_line:
            num = int(next_line.split("Found")[1].split("timetables")[0].strip())
            total_timetables += num
            
    elif "Iterative" in words :
        AlgCount["I"] = AlgCount.get("I", 0) + 1
        linenumber=data.index(k)
        next_line=data[linenumber+1]
        if "Generation Complete" in next_line:
            num = int(next_line.split("Found")[1].split("timetables")[0].strip())
            total_timetables += num
    #COunting All Others
    for i in ["GET","POST"]:
        if i in words:
            index = words.index(i)
            EP = words[index+1].strip()
            HP = words[index+2].strip()
            PM = words[index+3].strip()
            
            if "µs" in PM:
                PM_value = float(PM.replace("µs","")) / 1000   
            elif "ms" in PM:
                PM_value = float(PM.replace("ms",""))         
            else:
                PM_value = float(''.join([ch for ch in PM if ch.isdigit() or ch == "."]))
            
            Endpoint[EP] = Endpoint.get(EP, 0) + 1
            HTTP[HP] = HTTP.get(HP, 0) + 1
            if EP not in Perf:
                Perf[EP] = [PM_value]
            else:
                Perf[EP] += [PM_value]
    
    if "router:" in words:
        for w in words:
            if w.startswith("[") and w.endswith("]") and len(w) > 2:
                ID = w[1:-1]   
                UI.add(ID)      
                year = ID[:4]
                if year.isdigit():   
                    UserNumber[year] = UserNumber.get(year, 0) + 1
#Printing
print("Endpoints Accessed : ")
for k in Endpoint:
    print("  "+k, Endpoint[k], sep=" : ")

print("HTTP STATUS CODES : ")
for k in HTTP:
    print("  "+k, HTTP[k], sep=" : ")

for k in Perf:
    print("  "+k+":")
    print("Average Response Time : ", s.mean(Perf[k]))
    print("Maximum Response Time : ", max(Perf[k]))
    print()

print("Number Of Unique ID's : ", len(UI))
print("Users From Each Year : ")
for k in UserNumber:
    print("Batch of "+k, UserNumber[k], sep=" : ")

print("Total Number of Time Tables generated : ",total_timetables)
print("Mean Number of Time Tables generated : ",str((total_timetables/len(data)))+"  per line")
print("Back Tracking Algorithm was used ",str(AlgCount["B"])+" times")
print("Iterative Random Sampling Algorithm was used ",str(AlgCount["I"])+" times")
print("Now Printing Graphs ")


plt.figure(figsize=(10,6))
plt.bar(Endpoint.keys(), Endpoint.values(), color='skyblue')
plt.xticks(rotation=45, ha='right')
plt.xlabel("Endpoints")
plt.ylabel("Number of Requests")
plt.title("API Endpoint Popularity")
plt.show()


plt.figure(figsize=(6,4))
plt.bar(HTTP.keys(), HTTP.values(), color='lightcoral')
plt.xlabel("HTTP Status Code")
plt.ylabel("Number of Requests")
plt.title("HTTP Response Codes Distribution")
plt.show()


avg_time = {ep: s.mean(times) for ep, times in Perf.items()}

plt.figure(figsize=(10,6))
plt.bar(avg_time.keys(), avg_time.values(), color='salmon')
plt.xticks(rotation=45, ha='right')
plt.xlabel("Endpoints")
plt.ylabel("Average Response Time (ms)")
plt.title("Average Response Time per Endpoint")
plt.show()

plt.figure(figsize=(8,5))
plt.bar(UserNumber.keys(), UserNumber.values(), color='lightgreen')
plt.xlabel("Batch Year")
plt.ylabel("Number of Users")
plt.title("Users from Each Year")
plt.show()


plt.figure(figsize=(6,4))
plt.bar(AlgCount.keys(), AlgCount.values(), color='orange')
plt.ylabel("Number of Timetables Generated")
plt.title("Timetable Generation per Algorithm")
plt.show()

print('\n\n\nReport Generated')
