from animation_tools.elements import *
from animation_tools.primative_animation import *
from animation_tools.scene_animation import *
videoWidth = 3840
videoHeight = 2160
fps = 30
videoDuration = 35
sceneAnimator = SceneAnimation(videoWidth=videoWidth, videoHeight=videoHeight, fps=fps, videoDuration=videoDuration, outputFile='2.1.mp4')

# Animation primitives
# Table
line1 = Line(pt1=[0.1,0.2], pt2=[0.9,0.2], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line2 = Line(pt1=[0.1,0.2], pt2=[0.1,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line3 = Line(pt1=[0.1,0.3], pt2=[0.9,0.3], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line4 = Line(pt1=[0.9,0.2], pt2=[0.9,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line5 = Line(pt1=[0.1,0.8], pt2=[0.9,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line6 = Line(pt1=[0.3,0.2], pt2=[0.3,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line7 = Line(pt1=[0.5,0.2], pt2=[0.5,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
line8 = Line(pt1=[0.7,0.2], pt2=[0.7,0.8], colour=(255,255,255),thickness=5, drawProportion=0, frameWidth=videoWidth, frameHeight=videoHeight)
# Text
# Title
tableTitle = Text(text="Video Structure", org=[0.5,0.1], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=5, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
# Column Titles
column1Heading = Text(text="Robotic Components", org=[0.2,0.25], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2.3, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2Heading = Text(text="Software Components", org=[0.4,0.25], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2.3, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column3aHeading = Text(text="How All Components", org=[0.6,0.23], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2.3, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column3bHeading = Text(text="Work Together", org=[0.6,0.27], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2.3, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column4Heading = Text(text="Project Showcase", org=[0.8,0.25], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2.3, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
# Column Contents
# Column 1
column1aContents = Text(text="i. Physical parts", org=[0.2,0.35], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column1bContents = Text(text="ii. How pieces are moved", org=[0.2,0.40], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column1cContents = Text(text="around", org=[0.2,0.43], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
# Column 2
column2aContents = Text(text="i. User input into game", org=[0.4,0.35], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2bContents = Text(text="ii. Determining what", org=[0.4,0.40], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2cContents = Text(text="moves the robot makes", org=[0.4,0.43], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2dContents = Text(text="iii. How to move pieces to", org=[0.4,0.48], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2eContents = Text(text="get board into a", org=[0.4,0.51], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column2fContents = Text(text="desired position", org=[0.4,0.54], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
# Column 3
column3aContents = Text(text="i. How all the robotic and", org=[0.6,0.35], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column3bContents = Text(text="software components", org=[0.6,0.38], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column3cContents = Text(text="work together", org=[0.6,0.41], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
# Column 4
column4aContents = Text(text="i. Demonstration of the", org=[0.8,0.35], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)
column4bContents = Text(text="robotic chess board", org=[0.8,0.38], fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=2, colour=(255,255,255), drawProportion=0, progressiveDrawMode='letterByLetter', insertCursorThickness=10, frameWidth=videoWidth, frameHeight=videoHeight)





# Animations
# Heading ################################################################################################################
drawHeadingStartTime = 0
drawHeadingEndTime = 1.51

drawHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=drawHeadingStartTime, endTime=drawHeadingEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawHeading.addPrimitive(tableTitle)

holdHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=drawHeadingEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdHeading.addPrimitive(tableTitle)


# Table ################################################################################################################
tableLineStartTime = 1.51
tableLineEndTime = 3
offsetBetweenLines = 0.2

drawLine1 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine1.addPrimitive(line1)
holdLine1 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine1.addPrimitive(line1)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine3 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine3.addPrimitive(line3)
holdLine3 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine3.addPrimitive(line3)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine5 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine5.addPrimitive(line5)
holdLine5 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine5.addPrimitive(line5)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine2 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine2.addPrimitive(line2)
holdLine2 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine2.addPrimitive(line2)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine6 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine6.addPrimitive(line6)
holdLine6 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine6.addPrimitive(line6)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine7 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine7.addPrimitive(line7)
holdLine7 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine7.addPrimitive(line7)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine8 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine8.addPrimitive(line8)
holdLine8 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine8.addPrimitive(line8)

tableLineStartTime += offsetBetweenLines
tableLineEndTime += offsetBetweenLines
drawLine4 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=tableLineStartTime, endTime=tableLineEndTime, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawLine4.addPrimitive(line4)
holdLine4 = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=tableLineEndTime, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdLine4.addPrimitive(line4)


# Table Contents ################################################################################################################

columnHeadingDrawDuration = 1

column1HeadingStartTime = 2
column2HeadingStartTime = 2
column3aHeadingStartTime = 2
column3bHeadingStartTime = column3aHeadingStartTime + columnHeadingDrawDuration
column4HeadingStartTime = 2



drawColumn1Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column1HeadingStartTime, endTime=column1HeadingStartTime + columnHeadingDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn1Heading.addPrimitive(column1Heading)
drawColumn2Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2HeadingStartTime, endTime=column2HeadingStartTime + columnHeadingDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2Heading.addPrimitive(column2Heading)
drawColumn3aHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column3aHeadingStartTime, endTime=column3aHeadingStartTime + columnHeadingDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn3aHeading.addPrimitive(column3aHeading)
drawColumn3bHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column3bHeadingStartTime, endTime=column3bHeadingStartTime + columnHeadingDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn3bHeading.addPrimitive(column3bHeading)
drawColumn4Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column4HeadingStartTime, endTime=column4HeadingStartTime + columnHeadingDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn4Heading.addPrimitive(column4Heading)

columnContentDrawDuration = 1

column1aContentsStartTime = 6.04
column1bContentsStartTime = 8.00
column1cContentsStartTime = column1bContentsStartTime + columnContentDrawDuration
column2aContentsStartTime = 13.81
column2bContentsStartTime = 17
column2cContentsStartTime = column2bContentsStartTime + columnContentDrawDuration
column2dContentsStartTime = 18.81
column2eContentsStartTime = column2dContentsStartTime + columnContentDrawDuration
column2fContentsStartTime = column2eContentsStartTime + columnContentDrawDuration
column3aContentsStartTime = 22.62
column3bContentsStartTime = column3aContentsStartTime + columnContentDrawDuration
column3cContentsStartTime = column3bContentsStartTime + columnContentDrawDuration
column4aContentsStartTime = 28.5
column4bContentsStartTime = column4aContentsStartTime + columnContentDrawDuration



drawColumn1aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column1aContentsStartTime, endTime=column1aContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn1aContents.addPrimitive(column1aContents)
drawColumn1bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column1bContentsStartTime, endTime=column1bContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn1bContents.addPrimitive(column1bContents)
drawColumn1cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column1cContentsStartTime, endTime=column1cContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn1cContents.addPrimitive(column1cContents)
drawColumn2aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2aContentsStartTime, endTime=column2aContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2aContents.addPrimitive(column2aContents)
drawColumn2bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2bContentsStartTime, endTime=column2bContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2bContents.addPrimitive(column2bContents)
drawColumn2cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2cContentsStartTime, endTime=column2cContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2cContents.addPrimitive(column2cContents)
drawColumn2dContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2dContentsStartTime, endTime=column2dContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2dContents.addPrimitive(column2dContents)
drawColumn2eContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2eContentsStartTime, endTime=column2eContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2eContents.addPrimitive(column2eContents)
drawColumn2fContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column2fContentsStartTime, endTime=column2fContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn2fContents.addPrimitive(column2fContents)
drawColumn3aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column3aContentsStartTime, endTime=column3aContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn3aContents.addPrimitive(column3aContents)
drawColumn3bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column3bContentsStartTime, endTime=column3bContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn3bContents.addPrimitive(column3bContents)
drawColumn3cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column3cContentsStartTime, endTime=column3cContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn3cContents.addPrimitive(column3cContents)
drawColumn4aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column4aContentsStartTime, endTime=column4aContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn4aContents.addPrimitive(column4aContents)
drawColumn4bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=0, endDrawProportion=1, startTime=column4bContentsStartTime, endTime=column4bContentsStartTime + columnContentDrawDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
drawColumn4bContents.addPrimitive(column4bContents)


holdColumn1Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1HeadingStartTime + columnHeadingDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn1Heading.addPrimitive(column1Heading)
holdColumn2Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1HeadingStartTime + columnHeadingDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2Heading.addPrimitive(column2Heading)
holdColumn3aHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1HeadingStartTime + columnHeadingDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn3aHeading.addPrimitive(column3aHeading)
holdColumn3bHeading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1HeadingStartTime + columnHeadingDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn3bHeading.addPrimitive(column3bHeading)
holdColumn4Heading = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1HeadingStartTime + columnHeadingDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn4Heading.addPrimitive(column4Heading)


holdColumn1aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1aContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn1aContents.addPrimitive(column1aContents)
holdColumn1bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1bContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn1bContents.addPrimitive(column1bContents)
holdColumn1cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column1cContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn1cContents.addPrimitive(column1cContents)
holdColumn2aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2aContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2aContents.addPrimitive(column2aContents)
holdColumn2bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2bContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2bContents.addPrimitive(column2bContents)
holdColumn2cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2cContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2cContents.addPrimitive(column2cContents)
holdColumn2dContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2dContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2dContents.addPrimitive(column2dContents)
holdColumn2eContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2eContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2eContents.addPrimitive(column2eContents)
holdColumn2fContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column2fContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn2fContents.addPrimitive(column2fContents)
holdColumn3aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column3aContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn3aContents.addPrimitive(column3aContents)
holdColumn3bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column3bContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn3bContents.addPrimitive(column3bContents)
holdColumn3cContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column3cContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn3cContents.addPrimitive(column3cContents)
holdColumn4aContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column4aContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn4aContents.addPrimitive(column4aContents)
holdColumn4bContents = PrimitiveAnimation(startLocation=[0.0,0.0], endLocation=[0.0, 0.0], startDrawProportion=1, endDrawProportion=1, startTime=column4aContentsStartTime + columnContentDrawDuration, endTime=videoDuration, fps=fps, frameWidth=videoWidth, frameHeight=videoHeight)
holdColumn4bContents.addPrimitive(column4bContents)


# Animation rendering
sceneAnimator.addPrimitiveAnimation(drawHeading)
sceneAnimator.addPrimitiveAnimation(holdHeading)

sceneAnimator.addPrimitiveAnimation(drawLine1)
sceneAnimator.addPrimitiveAnimation(drawLine2)
sceneAnimator.addPrimitiveAnimation(drawLine3)
sceneAnimator.addPrimitiveAnimation(drawLine4)
sceneAnimator.addPrimitiveAnimation(drawLine5)
sceneAnimator.addPrimitiveAnimation(drawLine6)
sceneAnimator.addPrimitiveAnimation(drawLine7)
sceneAnimator.addPrimitiveAnimation(drawLine8)
sceneAnimator.addPrimitiveAnimation(holdLine1)
sceneAnimator.addPrimitiveAnimation(holdLine2)
sceneAnimator.addPrimitiveAnimation(holdLine3)
sceneAnimator.addPrimitiveAnimation(holdLine4)
sceneAnimator.addPrimitiveAnimation(holdLine5)
sceneAnimator.addPrimitiveAnimation(holdLine6)
sceneAnimator.addPrimitiveAnimation(holdLine7)
sceneAnimator.addPrimitiveAnimation(holdLine8)

sceneAnimator.addPrimitiveAnimation(drawColumn1Heading)
sceneAnimator.addPrimitiveAnimation(drawColumn2Heading)
sceneAnimator.addPrimitiveAnimation(drawColumn3aHeading)
sceneAnimator.addPrimitiveAnimation(drawColumn3bHeading)
sceneAnimator.addPrimitiveAnimation(drawColumn4Heading)

sceneAnimator.addPrimitiveAnimation(drawColumn1aContents)
sceneAnimator.addPrimitiveAnimation(drawColumn1bContents)
sceneAnimator.addPrimitiveAnimation(drawColumn1cContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2aContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2bContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2cContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2dContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2eContents)
sceneAnimator.addPrimitiveAnimation(drawColumn2fContents)
sceneAnimator.addPrimitiveAnimation(drawColumn3aContents)
sceneAnimator.addPrimitiveAnimation(drawColumn3bContents)
sceneAnimator.addPrimitiveAnimation(drawColumn3cContents)
sceneAnimator.addPrimitiveAnimation(drawColumn4aContents)
sceneAnimator.addPrimitiveAnimation(drawColumn4bContents)

sceneAnimator.addPrimitiveAnimation(holdColumn1Heading)
sceneAnimator.addPrimitiveAnimation(holdColumn2Heading)
sceneAnimator.addPrimitiveAnimation(holdColumn3aHeading)
sceneAnimator.addPrimitiveAnimation(holdColumn3bHeading)
sceneAnimator.addPrimitiveAnimation(holdColumn4Heading)

sceneAnimator.addPrimitiveAnimation(holdColumn1aContents)
sceneAnimator.addPrimitiveAnimation(holdColumn1bContents)
sceneAnimator.addPrimitiveAnimation(holdColumn1cContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2aContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2bContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2cContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2dContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2eContents)
sceneAnimator.addPrimitiveAnimation(holdColumn2fContents)
sceneAnimator.addPrimitiveAnimation(holdColumn3aContents)
sceneAnimator.addPrimitiveAnimation(holdColumn3bContents)
sceneAnimator.addPrimitiveAnimation(holdColumn3cContents)
sceneAnimator.addPrimitiveAnimation(holdColumn4aContents)
sceneAnimator.addPrimitiveAnimation(holdColumn4bContents)

sceneAnimator.renderAnimation()


