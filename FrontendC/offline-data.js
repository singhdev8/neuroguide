// Made by data/build_offline.py. Do not edit by hand.
const OFFLINE_DATA = {
 "labels": {
  "Anxiety": "Emotion",
  "Stress": "Emotion",
  "Depression": "Emotion",
  "Fatigue": "Emotion",
  "Burnout": "Emotion",
  "Overthinking": "Emotion",
  "Loneliness": "Emotion",
  "Anger": "Emotion",
  "Fear": "Emotion",
  "Low Self-Esteem": "Emotion",
  "Insomnia": "Symptom",
  "Low Focus": "Symptom",
  "Low Energy": "Symptom",
  "Restlessness": "Symptom",
  "Irritability": "Symptom",
  "Mental Fog": "Symptom",
  "Headache": "Symptom",
  "Sadness": "Symptom",
  "Negative Thinking": "Symptom",
  "Lack of Motivation": "Symptom",
  "Panic": "Symptom",
  "Muscle Tension": "Symptom",
  "Procrastination": "Behavior",
  "Social Withdrawal": "Behavior",
  "Doomscrolling": "Behavior",
  "Overworking": "Behavior",
  "Avoidance": "Behavior",
  "Overthinking Behavior": "Behavior",
  "Meditation": "Technique",
  "Breathing Exercise": "Technique",
  "Journaling": "Technique",
  "Walking": "Technique",
  "Yoga": "Technique",
  "Pomodoro Technique": "Technique",
  "Sleep Routine": "Technique",
  "Digital Detox": "Technique",
  "Gratitude Practice": "Technique",
  "Power Nap": "Technique",
  "Hydration": "Technique",
  "Exercise": "Technique",
  "Music Therapy": "Technique",
  "Talk to Friend": "Technique",
  "Reading": "Technique",
  "Mindfulness": "Technique",
  "Cognitive Restructuring": "Technique",
  "Exposure Therapy": "Technique",
  "Time Management": "Technique",
  "Goal Setting": "Technique",
  "Calm Mind": "Benefit",
  "Better Sleep": "Benefit",
  "Improved Focus": "Benefit",
  "Increased Energy": "Benefit",
  "Stress Relief": "Benefit",
  "Emotional Balance": "Benefit",
  "Improved Confidence": "Benefit",
  "Mental Clarity": "Benefit",
  "Resilience": "Benefit",
  "Motivation": "Benefit",
  "Healthy Routine": "Lifestyle",
  "Social Connection": "Lifestyle",
  "Work-Life Balance": "Lifestyle",
  "Self Care": "Lifestyle"
 },
 "links": [
  [
   "Anxiety",
   "CAUSES",
   "Panic"
  ],
  [
   "Anxiety",
   "CAUSES",
   "Insomnia"
  ],
  [
   "Stress",
   "CAUSES",
   "Low Focus"
  ],
  [
   "Stress",
   "CAUSES",
   "Headache"
  ],
  [
   "Depression",
   "CAUSES",
   "Sadness"
  ],
  [
   "Depression",
   "CAUSES",
   "Low Energy"
  ],
  [
   "Fatigue",
   "CAUSES",
   "Mental Fog"
  ],
  [
   "Burnout",
   "CAUSES",
   "Low Energy"
  ],
  [
   "Overthinking",
   "CAUSES",
   "Negative Thinking"
  ],
  [
   "Anger",
   "CAUSES",
   "Irritability"
  ],
  [
   "Low Focus",
   "LEADS_TO",
   "Procrastination"
  ],
  [
   "Sadness",
   "LEADS_TO",
   "Social Withdrawal"
  ],
  [
   "Negative Thinking",
   "LEADS_TO",
   "Overthinking Behavior"
  ],
  [
   "Low Energy",
   "LEADS_TO",
   "Avoidance"
  ],
  [
   "Stress",
   "LEADS_TO",
   "Doomscrolling"
  ],
  [
   "Procrastination",
   "MANAGED_BY",
   "Pomodoro Technique"
  ],
  [
   "Social Withdrawal",
   "MANAGED_BY",
   "Talk to Friend"
  ],
  [
   "Doomscrolling",
   "MANAGED_BY",
   "Digital Detox"
  ],
  [
   "Overworking",
   "MANAGED_BY",
   "Work-Life Balance"
  ],
  [
   "Avoidance",
   "MANAGED_BY",
   "Goal Setting"
  ],
  [
   "Insomnia",
   "TREATED_BY",
   "Sleep Routine"
  ],
  [
   "Insomnia",
   "TREATED_BY",
   "Meditation"
  ],
  [
   "Low Focus",
   "TREATED_BY",
   "Mindfulness"
  ],
  [
   "Mental Fog",
   "TREATED_BY",
   "Reading"
  ],
  [
   "Irritability",
   "TREATED_BY",
   "Breathing Exercise"
  ],
  [
   "Panic",
   "TREATED_BY",
   "Breathing Exercise"
  ],
  [
   "Anxiety",
   "IMPROVES",
   "Breathing Exercise"
  ],
  [
   "Stress",
   "IMPROVES",
   "Meditation"
  ],
  [
   "Depression",
   "IMPROVES",
   "Walking"
  ],
  [
   "Burnout",
   "IMPROVES",
   "Digital Detox"
  ],
  [
   "Overthinking",
   "IMPROVES",
   "Journaling"
  ],
  [
   "Meditation",
   "LEADS_TO",
   "Calm Mind"
  ],
  [
   "Breathing Exercise",
   "LEADS_TO",
   "Calm Mind"
  ],
  [
   "Sleep Routine",
   "LEADS_TO",
   "Better Sleep"
  ],
  [
   "Pomodoro Technique",
   "LEADS_TO",
   "Improved Focus"
  ],
  [
   "Walking",
   "LEADS_TO",
   "Increased Energy"
  ],
  [
   "Exercise",
   "LEADS_TO",
   "Increased Energy"
  ],
  [
   "Journaling",
   "LEADS_TO",
   "Emotional Balance"
  ],
  [
   "Gratitude Practice",
   "LEADS_TO",
   "Improved Confidence"
  ],
  [
   "Mindfulness",
   "LEADS_TO",
   "Mental Clarity"
  ],
  [
   "Cognitive Restructuring",
   "LEADS_TO",
   "Resilience"
  ],
  [
   "Calm Mind",
   "SUPPORTS",
   "Self Care"
  ],
  [
   "Better Sleep",
   "SUPPORTS",
   "Healthy Routine"
  ],
  [
   "Improved Focus",
   "SUPPORTS",
   "Work-Life Balance"
  ],
  [
   "Emotional Balance",
   "SUPPORTS",
   "Social Connection"
  ]
 ],
 "keywords": {
  "Anxiety": "\\banxi|\\bnervous|\\bworr(?:y|ied|ying)|\\buneasy",
  "Stress": "\\bstress|\\boverwhelm|\\bunder pressure|\\btense\\b",
  "Depression": "\\bdepress|\\bsad\\b|\\bunhappy|\\blow mood|\\bfeel(?:ing)? (?:so |very |really )?(?:low|down)\\b",
  "Fatigue": "\\bfatigue|\\btired|\\bdrained|\\bexhaust",
  "Burnout": "\\bburn(?:t|ed|ing)?[ -]?out",
  "Overthinking": "\\bover ?think|\\bracing thoughts|\\bstop thinking",
  "Anger": "\\bangry|\\banger\\b|\\bfurious|\\bfrustrat",
  "Insomnia": "\\binsomnia|\\bsleepless|\\b(?:cannot|cant|not|trouble|hard to|unable to|struggle to) (?:\\w+ )?sleep|\\bawake at night",
  "Low Focus": "\\b(?:cannot|can not|cant|trouble|hard to|unable to|low|no) (?:focus|concentrat)|\\bdistracted",
  "Irritability": "\\birritab|\\birritated|\\bannoyed",
  "Mental Fog": "\\bfoggy|\\b(?:mental|brain) fog",
  "Panic": "\\bpanic"
 },
 "crisisPatterns": [
  "\\bsuicid",
  "\\bkill(?:ing)? (?:my ?self|me)\\b(?! with)",
  "\\b(?:end|ending|take|taking) my (?:own )?life\\b",
  "\\bend(?:ing)? it all\\b",
  "\\b(?:want|wanna|going|ready|wish i could|rather) (?:to )?(?:die|be dead)\\b(?! of)",
  "\\bwish i (?:was|were) (?:dead|never born)\\b",
  "\\b(?:do not|dont|no longer) (?:want to|wanna) (?:live|be alive|exist|wake up|be here)\\b",
  "\\b(?:no reason|nothing) (?:left )?to live\\b",
  "\\bbetter off (?:dead|without me)\\b",
  "\\bcan(?:not|t| not) go on (?:living|anymore|any more|like this)\\b",
  "\\b(?:hurt|hurting|harm|harming|cut|cutting) my ?self\\b",
  "\\bself[ -]?harm",
  "\\boverdos",
  "\\bkhud ?k(?:u|oo)shi\\b",
  "\\b(?:mar|marna|mar jana) ch(?:a|aa)ht[aei]\\b",
  "\\bmujhe mar(?:na|jana) h(?:ai|e)\\b",
  "\\bje?ena nah?i+n? ch(?:a|aa)ht[aei]\\b",
  "\\bjeene ka mann? nah?i+",
  "आत्महत्या",
  "मरना चाहत",
  "जीना नहीं चाहत"
 ],
 "crisis": {
  "crisis": true,
  "message": "It sounds like you may be going through something very painful, and I'm glad you said it. I'm a simple app and can't give you the help you deserve right now, but a real person can. Please contact one of these now. If you can, ask someone you trust to stay with you.",
  "helplines": [
   {
    "name": "Emergency services (India)",
    "contact": "112",
    "link": "tel:112",
    "note": "If you are in immediate danger or already hurt. Outside India, call your local emergency number."
   },
   {
    "name": "Tele-MANAS (India)",
    "contact": "14416",
    "link": "tel:14416",
    "note": "Free government mental health helpline, open 24 hours a day."
   },
   {
    "name": "Find A Helpline (other countries)",
    "contact": "findahelpline.com",
    "link": "https://findahelpline.com",
    "note": "Helplines listed by country."
   }
  ]
 }
};
