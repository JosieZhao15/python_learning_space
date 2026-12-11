import imageio.v3 as iio

filenames = [
    'CodeDex/python-projects/2-final-projects/1-create-a-gif/team-gif/team-pic1.png',
    'CodeDex/python-projects/2-final-projects/1-create-a-gif/team-gif/team-pic2.png'
    ]
images = [ ]

for file in filenames:
    images.append(iio.imread(file)) 
    # the imread method loads an image based on the file path

iio.imwrite('CodeDex/python-projects/2-final-projects/1-create-a-gif/team.gif', images, duration = 500, loop = 0)