import imageio.v3 as iio

filenames = ['team-gif/team-pic1.png', 'team-gif/team-pic2.png']
images = [ ]

for file in filenames:
    images.append(iio.imread(file)) 
    # the imread method loads an image based on the file path

iio.imwrite('team.gif', images, duration = 500, loop = 0)