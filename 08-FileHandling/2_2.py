seven_wonders = ['Great Wall of China', 'Petra', 'Christ the Redeemer', 'Machu Picchu', 'Chichen Itza', 'Roman Colosseum', 'Taj Mahal']
with open('seven_wonders.txt', 'w', encoding='utf-8') as file:
    for item in sorted(seven_wonders):
        file.write(item + '\n')
