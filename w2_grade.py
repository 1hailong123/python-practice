students = []
students.append({"name": "小明", "math": 90, "en": 85})
students.append({"name": "小红", "math": 78, "en": 92})
students.append({"name": "小刚", "math": 65, "en": 70})
# students[0]["avg"]=(students[0]["math"]+students[0]["en"])/2
# students[1]["avg"]=(students[1]["math"]+students[1]["en"])/2
# students[2]["avg"]=(students[2]["math"]+students[2]["en"])/2
for s in students:
    s["avg"] = (s["math"] + s["en"]) / 2
students.sort(key=lambda s: s["avg"], reverse=True)
for s in students:
    print(f"{s['name']:>4}  数学{s['math']}  英语{s['en']}  平均{s['avg']:.1f}")