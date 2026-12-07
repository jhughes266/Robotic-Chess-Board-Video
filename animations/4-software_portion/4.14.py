from animation_tools.elements import *
from animation_tools.primative_animation import *
from animation_tools.scene_animation import *
import math

class RealWorldButtons:
    def __init__(self, sceneAnimator, boardImageWidth, topLeftX, topLeftY, videoWidth, videoHeight, fps):
        self.__sceneAnimator = sceneAnimator
        self.__videoWidth = videoWidth
        self.__videoHeight = videoHeight
        self.__fps = fps
        self.__boardImage = Image(topLeft=[topLeftX, topLeftY],
                                  imgPath='../resources/birds_eye_view.jpg',
                                  imageWidth=boardImageWidth,
                                  colour=None, drawProportion=0, maxNumBlurs=0,
                                  frameWidth=videoWidth, frameHeight=videoHeight,
                                  onlyKeepMonoChrome=False)

        self.__squareButtonPrimitiveList = []

        boardTopLeftX = topLeftX + boardImageWidth * 0.53
        boardTopLeftY = topLeftY + boardImageWidth * (videoWidth/videoHeight) * 0.11
        squareWidth = boardImageWidth / 32
        print(squareWidth)
        squareHeight = squareWidth * (videoWidth/videoHeight)

        buttonColour = (255,255,255)

        # board squares
        for i in range(8):
            for j in range(8):
                curX = boardTopLeftX + i * squareWidth
                curY = boardTopLeftY + j * squareHeight
                self.__squareButtonPrimitiveList.append(
                    ColourChangeRectangle(pt1=[curX, curY],
                              pt2=[curX + squareWidth, curY + squareHeight],
                              firstColour=buttonColour,
                              secondColour=buttonColour,
                              thirdColour=buttonColour,
                              thickness=5, drawProportion=0,
                              frameWidth=videoWidth, frameHeight=videoHeight))


        # origin / square confirmation
        self.__originConfirmationPrimitives = []
        originTopLeftX = boardTopLeftX + 10 * squareWidth
        originTopLeftY = boardTopLeftY - squareHeight
        self.__originConfirmationPrimitives.append(ColourChangeRectangle(
                              pt1=[originTopLeftX, originTopLeftY],
                              pt2=[originTopLeftX + 5 * squareWidth, originTopLeftY + 4 * squareHeight],
                              firstColour=buttonColour,
                              secondColour=buttonColour,
                              thirdColour=buttonColour,
                              thickness=5, drawProportion=0,
                              frameWidth=videoWidth, frameHeight=videoHeight))
        self.__originConfirmationPrimitives.append(Text(text='CONFIRM', org=[originTopLeftX + (5 * squareWidth) / 2, originTopLeftY + (4 * squareHeight) / 2], fontFace=cv2.FONT_HERSHEY_TRIPLEX,
                                                        fontScale=1.5,
                                                        colour=buttonColour, drawProportion=0, progressiveDrawMode='enlarge',
                                                        insertCursorThickness=5,
                                                        frameWidth=videoWidth, frameHeight=videoHeight, drawOverElementsBehind=True))

        # reset
        self.__resetPrimitives = []
        resetTopLeftX = boardTopLeftX + 10 * squareWidth
        resetTopLeftY = boardTopLeftY + 6 * squareHeight
        self.__resetPrimitives.append(ColourChangeRectangle(
            pt1=[resetTopLeftX, resetTopLeftY],
            pt2=[resetTopLeftX + 5 * squareWidth, resetTopLeftY + 2 * squareHeight],
            firstColour=buttonColour,
            secondColour=buttonColour,
            thirdColour=buttonColour,
            thickness=5, drawProportion=0,
            frameWidth=videoWidth, frameHeight=videoHeight))
        self.__resetPrimitives.append(
            Text(text='RESET', org=[resetTopLeftX + (5 * squareWidth) / 2, resetTopLeftY + (2 * squareHeight) / 2],
                 fontFace=cv2.FONT_HERSHEY_TRIPLEX,
                 fontScale=1.5,
                 colour=buttonColour, drawProportion=0, progressiveDrawMode='enlarge',
                 insertCursorThickness=5,
                 frameWidth=videoWidth, frameHeight=videoHeight, drawOverElementsBehind=True))


        # mapping arrow
        startX = topLeftX + boardImageWidth
        startY = boardTopLeftY + 4 * squareHeight
        arrowLength = boardImageWidth * .2
        self.__mappingArrowPrimitives = []
        self.__mappingArrowPrimitives.append(ArrowedLine(pt1=[startX, startY],
                                                         pt2=[startX + arrowLength, startY],
                                                         colour=(255, 255, 255), thickness=5, drawProportion=0,
                                                         frameWidth=videoWidth, frameHeight=videoHeight))

        self.__mappingArrowPrimitives.append(
            Text(text='Mapping', org=[startX + arrowLength / 2, startY - squareHeight],
                 fontFace=cv2.FONT_HERSHEY_TRIPLEX,
                 fontScale=1.5,
                 colour=(255, 255, 255), drawProportion=0, progressiveDrawMode='letterByLetter',
                 insertCursorThickness=5,
                 frameWidth=videoWidth, frameHeight=videoHeight, drawOverElementsBehind=True))

        # Screen image
        self.__screenImage = Image(topLeft=[startX + arrowLength, topLeftY],
                                   imgPath='../resources/screen.jpg',
                                   imageWidth=boardImageWidth,
                                   colour=None, drawProportion=0, maxNumBlurs=0,
                                   frameWidth=videoWidth, frameHeight=videoHeight,
                                   onlyKeepMonoChrome=False)


    def drawInMappingArrow(self, startTime, drawDuration, holdDuration):
        drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=0, endDrawProportion=1,
                                           startTime=startTime,
                                           endTime=startTime + drawDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=1, endDrawProportion=1,
                                           startTime=startTime + drawDuration,
                                           endTime=startTime + drawDuration + holdDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        for primitive in self.__mappingArrowPrimitives:

            drawAnimation.addPrimitive(primitive)
            holdAnimation.addPrimitive(primitive)

        self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
        self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)

    def drawInScreenImage(self, startTime, drawDuration, holdDuration):
        drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=0, endDrawProportion=1,
                                           startTime=startTime,
                                           endTime=startTime + drawDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=1, endDrawProportion=1,
                                           startTime=startTime + drawDuration,
                                           endTime=startTime + drawDuration + holdDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)


        drawAnimation.addPrimitive(self.__screenImage)
        holdAnimation.addPrimitive(self.__screenImage)

        self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
        self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)



    def drawInBoardImage(self, startTime, drawDuration, holdDuration):
        drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=0, endDrawProportion=1,
                                           startTime=startTime,
                                           endTime=startTime + drawDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=1, endDrawProportion=1,
                                           startTime=startTime + drawDuration,
                                           endTime=startTime + drawDuration + holdDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)


        drawAnimation.addPrimitive(self.__boardImage)
        holdAnimation.addPrimitive(self.__boardImage)

        self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
        self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)

    def drawInConfirmation(self, startTime, drawDuration, holdDuration):
        drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=0, endDrawProportion=1,
                                           startTime=startTime,
                                           endTime=startTime + drawDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=1, endDrawProportion=1,
                                           startTime=startTime + drawDuration,
                                           endTime=startTime + drawDuration + holdDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        for primitive in self.__originConfirmationPrimitives:

            drawAnimation.addPrimitive(primitive)
            holdAnimation.addPrimitive(primitive)

        self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
        self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)

    def drawInReset(self, startTime, drawDuration, holdDuration):
        drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=0, endDrawProportion=1,
                                           startTime=startTime,
                                           endTime=startTime + drawDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                           startDrawProportion=1, endDrawProportion=1,
                                           startTime=startTime + drawDuration,
                                           endTime=startTime + drawDuration + holdDuration,
                                           fps=self.__fps, frameWidth=self.__videoWidth, frameHeight=self.__videoHeight)

        for primitive in self.__resetPrimitives:

            drawAnimation.addPrimitive(primitive)
            holdAnimation.addPrimitive(primitive)

        self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
        self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)


    def drawInSquares(self, startTime, drawDuration, videoDuration):

        individualSquareDrawDuration = drawDuration / (len(self.__squareButtonPrimitiveList) + 1)
        for i, primitive in enumerate(self.__squareButtonPrimitiveList):
            startTimeCur = startTime + individualSquareDrawDuration * i
            drawAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                               startDrawProportion=0, endDrawProportion=1,
                                               startTime=startTimeCur,
                                               endTime=startTimeCur + individualSquareDrawDuration,
                                               fps=self.__fps, frameWidth=self.__videoWidth,
                                               frameHeight=self.__videoHeight)

            holdAnimation = PrimitiveAnimation(startLocation=[0.0, 0.0], endLocation=[0.0, 0.0],
                                               startDrawProportion=1, endDrawProportion=1,
                                               startTime=startTimeCur + individualSquareDrawDuration,
                                               endTime=videoDuration,
                                               fps=self.__fps, frameWidth=self.__videoWidth,
                                               frameHeight=self.__videoHeight)

            drawAnimation.addPrimitive(primitive)
            holdAnimation.addPrimitive(primitive)

            self.__sceneAnimator.addPrimitiveAnimation(drawAnimation)
            self.__sceneAnimator.addPrimitiveAnimation(holdAnimation)



videoWidth = int(3840)
videoHeight = int(2160)
fps = 60
videoDuration = 20
sceneAnimator = SceneAnimation(videoWidth=videoWidth, videoHeight=videoHeight, fps=fps, videoDuration=videoDuration,
                               outputFile='4.14.mp4')

realWorldButtons = RealWorldButtons(sceneAnimator=sceneAnimator,
                                    boardImageWidth=0.4,
                                    topLeftX=.05, topLeftY=0.3,
                                    videoWidth=videoWidth, videoHeight=videoHeight,
                                    fps=fps)

realWorldButtons.drawInBoardImage(startTime=1, drawDuration=1, holdDuration=videoDuration)
realWorldButtons.drawInSquares(startTime=6.60, drawDuration=2.4, videoDuration=videoDuration)
realWorldButtons.drawInConfirmation(startTime=9, drawDuration=2.3, holdDuration=videoDuration)
realWorldButtons.drawInReset(startTime=11.30, drawDuration=1.6, holdDuration=videoDuration)
realWorldButtons.drawInScreenImage(startTime=12.91, drawDuration=3, holdDuration=videoDuration)
realWorldButtons.drawInMappingArrow(startTime=16, drawDuration=2, holdDuration=videoDuration)




sceneAnimator.renderAnimation()