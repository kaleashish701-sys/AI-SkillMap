CAREERS = {
    "Data Scientist": {"weights": {"Python":.22,"Statistics":.20,"Mathematics":.16,"SQL":.14,"Data Analysis":.14,"Machine Learning":.14}},
    "Python Developer": {"weights": {"Python":.32,"Problem Solving":.20,"SQL":.14,"Git":.12,"APIs":.12,"Testing":.10}},
    "Data Analyst": {"weights": {"Excel":.18,"SQL":.20,"Python":.16,"Statistics":.16,"Data Visualization":.18,"Communication":.12}},
    "Web Developer": {"weights": {"HTML/CSS":.22,"JavaScript":.22,"Python":.16,"APIs":.14,"Git":.12,"Problem Solving":.14}},
    "AI/ML Engineer": {"weights": {"Python":.22,"Mathematics":.18,"Statistics":.16,"Machine Learning":.20,"Data Handling":.12,"Git":.12}}
}
LEVEL_SCORE = {"Not started":0,"Beginner":25,"Basic":45,"Intermediate":70,"Advanced":90}
def readiness_score(career, skills):
    return round(sum(LEVEL_SCORE.get(skills.get(k,"Not started"),0)*w for k,w in CAREERS[career]["weights"].items()))
def skill_analysis(career, skills):
    return [{"skill":k,"level":skills.get(k,"Not started"),"score":LEVEL_SCORE.get(skills.get(k,"Not started"),0),
             "importance":round(w*100),"gap":max(0,70-LEVEL_SCORE.get(skills.get(k,"Not started"),0))}
            for k,w in CAREERS[career]["weights"].items()]
def build_roadmap(career, skills):
    rows=sorted(skill_analysis(career,skills),key=lambda x:(-x["gap"],-x["importance"]))
    return [{"skill":r["skill"],"goal":f"Build {r['skill']} from {r['level'].lower()} toward {'intermediate' if r['score']<70 else 'advanced'}",
             "action":f"Study the fundamentals of {r['skill']}, practise with 3 small exercises, then complete one mini-project.",
             "duration":"1–2 weeks" if r["score"]<45 else "1 week"} for r in rows if r["gap"]>0][:5]
