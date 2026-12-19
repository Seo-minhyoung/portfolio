"""Rebuild every book cover in ../works from the original images in ./source.

Run from anywhere:  python3 _tools/make_covers.py
Needs Pillow and numpy:  pip3 install pillow numpy
"""
import os
from poster import poster, band

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, 'source') + '/'
W = os.path.join(HERE, '..', 'works') + '/'

# poster(source, title (\n = line break), date, output, focus_x 0..1, role, zoom)
poster(S + 'love-so-sweet-fulllook.png', 'dita\n‘love so sweet’ MV', 'Oct 2025', W + 'c-love-so-sweet.jpg', 0.53, 'Stylist')
poster(S + 'hey-girl-mv.png', 'Pagaehun\n‘Hey Girl’ MV', 'Jul 2026', W + 'c-hey-girl.jpg', 0.522, 'Co-Creative Director & Costume Designer')
poster(S + 'my-favorite-view.png', 'dita\n‘My Favorite\nView’ MV', 'Aug 2026', W + 'c-my-favorite-view.jpg', 0.522, 'Co-Creative Director & Styling Director', 1.13)
poster(S + 'dita-rip.jpg', 'dita ‘R.I.P’\nMerch Lookbook\n& Fashion Film', 'May 2026', W + 'c-dita-rip.jpg', 0.5, 'Stylist')
poster(S + 'rip-visualiser.jpg', 'dita ‘R.I.P’\nVisualiser', 'Apr 2026', W + 'c-rip-visualiser.jpg', 0.6, 'Styling Director')
poster(S + 'kandi.jpg', 'KANDI\n25 F/W', 'Aug 2025', W + 'c-kandi.jpg', 0.5, 'Stylist')
poster(S + 'yee-yeon.jpg', 'Yee Yeon\nProfile', 'Dec 2025', W + 'c-yee-yeon.jpg', 0.0, 'Stylist')
poster(S + 'ewoll.jpg', 'Ewoll\nProfile', 'Dec 2025', W + 'c-ewoll.jpg', 0.0, 'Stylist')
poster(S + 'shana.jpg', 'Shana\nPortfolio Work', 'Mar 2025', W + 'c-shana.jpg', 1.0, 'Stylist', glow=235)
poster(S + 'timid-freak-main.jpg', 'Timid Freak\n25 S/S', 'Dec 2024', W + 'c-timid-freak.jpg', 0.0, 'Stylist', ink=(110, 18, 32), glow=235)  # burgundy title

# Finished artwork that already carries its own title (album covers): image on top, role/date band below
band(S + 'hey-girl-album-blue.jpg', 'Stylist', 'Jun 2026', W + 'c-hey-girl-album.jpg')
