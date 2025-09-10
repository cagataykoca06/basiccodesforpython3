drinks = ["espresso", "chai", "decaf", "drip"]
caffeine = [64, 40, 0, 120]

zipped_drinks = zip(drinks, caffeine)

drinks_to_caffeine = {key:value for key, value in zip(drinks, caffeine)}
print(drinks_to_caffeine)


songs = ["Like a Rolling Stone", "Satisfaction", "Imagine", "What's Going On", "Respect", "Good Vibrations"]
playcounts = [78, 29, 44, 21, 89, 5]

zipped_song_playcounts = zip(songs, playcounts)

plays = {key:value for key, value in zip(songs, playcounts)}

plays.update({"Purple Haze": 1})

plays["Respect"] = 94


plays.update({"Sunday Feelings": " "})
library = {"The Best Songs" : plays, "Sunday Feelings" : {}} 

print(library)
