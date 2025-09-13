def convert_mood(mood_list):
    mood_map ={
        "senang":"😁"
        "biasa":"😃"
        "sedih":"😢"
        "semangat":"🐱‍🏍"
    }

return list(map(lambda m: convert_mood.get(m, "🤷‍♂️")))