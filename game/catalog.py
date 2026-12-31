"""The games shown on the home and library pages.

To add a game, add one line to a list below and put its square picture in
game/static/main/. Use "page" for a game on this site (its name in urls.py)
or "link" for a game hosted somewhere else.
"""

DOWNLOADS = [
    {'title': 'Whitestone Throne', 'image': 'main/whitestone-throne.jpg',
     'link': 'https://github.com/SapporoAlex/Whitestone-Throne-Download/releases/latest/download/Whitestone-Throne-Setup.exe',
     'download': True, 'note': 'Windows 10 and 11, 313 MB'},
]

GAMES = [
    {'title': 'African President', 'image': 'main/africanPresident.jpg', 'page': 'african_president'},
    {'title': 'Animal Hangman', 'image': 'main/animalHangman.jpg', 'page': 'animal_hangman'},
    {'title': 'Block By Block', 'image': 'main/bbb.jpg', 'page': 'block_by_block'},
    {'title': 'Bust a Nut', 'image': 'main/bustANut.jpg', 'page': 'bust_a_nut'},
    {'title': 'Crazy Cat Lady', 'image': 'main/ccl3d.jpg', 'link': 'https://sapporoalex.github.io/Game-Crazy-Cat-Lady/'},
    {'title': 'Cat Owner', 'image': 'main/catOwner.png', 'page': 'cat_owner'},
    {'title': 'Defender', 'image': 'main/defender.jpg', 'link': 'https://sapporoalex.github.io/Game-Defender/'},
    {'title': 'Defender: Hold the Line', 'image': 'main/defender-hold-the-line.jpg', 'link': 'https://sapporoalex.github.io/Game-Defender-3D/'},
    {'title': 'Dungeon Quest', 'image': 'main/dungeon-quest.jpg', 'link': 'https://sapporoalex.github.io/Game-Dungeon-Quest/'},
    {'title': 'Dungeon Quest 3D', 'image': 'main/dq3d.jpg', 'link': 'https://sapporoalex.github.io/Game-Dungeon-Quest-3D/'},
    {'title': 'Earth Expert', 'image': 'main/ee.jpg', 'link': 'https://sapporoalex.github.io/earth-expert/'},
    {'title': 'Hammy Racing', 'image': 'main/hammyRacing.jpg', 'page': 'hammy_racing'},
    {'title': 'Hammy Stop!', 'image': 'main/icon.jpg', 'page': 'hammy_stop'},
    {'title': 'Hammy Stop! (original version)', 'image': 'main/hammy-stop-original.jpg', 'link': 'https://sapporoalex.github.io/Game-Hammy-Stop/'},
    {'title': 'Lady Snowblood in Kaibutsuland', 'image': 'main/lsim.jpg', 'link': 'https://sapporoalex.github.io/Java-Platformer/'},
    {'title': 'Prefecture Perfect', 'image': 'main/prefecturePerfect.jpg', 'page': 'prefecture_perfect'},
    {'title': 'Snake', 'image': 'main/snake.jpg', 'link': 'https://sapporoalex.github.io/Game-Snake/'},
    {'title': 'Unicorn Jump', 'image': 'main/unicorn-jump.jpg', 'link': 'https://sapporoalex.github.io/Game-Unicorn-Jump/'},
]
