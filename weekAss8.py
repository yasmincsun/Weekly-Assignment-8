import ffmpeg
import json

def probing(imagePath, outputFile):

    probeResults = ffmpeg.probe(imagePath)
    metaString = json.dumps(probeResults, indent=4)
    with open(outputFile, 'w') as line:
        line.write(metaString)
            
    print(f"Metadata exported to {outputFile}")
        

inputImage = 'Law.jpg'
outputTxt = 'weekAss8Meta.txt'

probing(inputImage, outputTxt)
