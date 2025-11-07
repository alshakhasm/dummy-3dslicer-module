#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
DummySlicerModule: A basic dummy module for 3D Slicer

This module serves as a template and demonstration of a basic 3D Slicer module structure.
It implements a simple image processing operation to validate the module framework.

Author: Mohammad
Date: November 2025
License: Apache 2.0
"""

import logging
import os

import vtk
import qt
import ctk
import slicer
from slicer.i18n import tr as _
from slicer.i18n import translate
from slicer.ScriptedLoadableModule import *
from slicer.util import VTKObservationMixin

# Logging setup
logger = logging.getLogger(__name__)

#
# DummySlicerModule
#

# Module metadata - required for Slicer module recognition
__version__ = "1.0.0"
__author__ = "Mohammad"

class DummySlicerModule(ScriptedLoadableModule):
    """Uses ScriptedLoadableModule base class, available at:
    https://github.com/Slicer/Slicer/blob/main/Base/Python/slicer/ScriptedLoadableModule.py
    """

    def __init__(self, parent):
        ScriptedLoadableModule.__init__(self, parent)
        self.parent = parent
        if parent:
            self.parent.title = _("Dummy Slicer Module")
            self.parent.categories = [translate("qSlicerAbstractCoreModule", "Examples")]
            self.parent.dependencies = []
            self.parent.contributors = ["Mohammad (Developer)"]
        
            # Module help and description
            self.parent.helpText = _("""
This is a dummy module created as a template for 3D Slicer module development.
It demonstrates the basic structure and functionality required for a Slicer module.

Features:
- Basic volume processing
- Simple threshold operation
- Module GUI with controls
- Proper logging and error handling
- Unit tests and validation

This module can be used as a starting point for developing more complex Slicer modules.
""")
            
            # Acknowledgements
            self.parent.acknowledgementText = _("""
This file was originally developed as a template for 3D Slicer module development.
It follows the standard Slicer module structure and best practices.
""")

            # Additional initialization step after application startup is complete
            # Commented out to avoid loading issues - can be enabled later if needed
            # slicer.app.connect("startupCompleted()", registerSampleData)

    def onStartupCompleted(self):
        """Called when the application finishes starting up."""
        logger.info("DummySlicerModule loaded successfully")

#
# Register sample data sets in Sample Data module
#

def registerSampleData():
    """
    Add data sets to Sample Data module.
    """
    # It is always recommended to provide sample data for users to make it easy to try the module,
    # but if no sample data is available then this method (and the corresponding startupCompleted signal connection) can be removed.
    
    import SampleData
    iconsPath = os.path.join(os.path.dirname(__file__), 'Resources/Icons')

    # Register sample data
    SampleData.SampleDataLogic.registerCustomSampleDataSource(
        category='DummySlicerModule',
        sampleName='DummySample1',
        uris="https://github.com/Slicer/SlicerTestingData/releases/download/SHA256/cc211f0dfd9a05ca3841ce1141b292898b2dd2d3f08286affadf823a7e58df93",
        fileNames='MR-head25.nrrd',
        checksums='SHA256:cc211f0dfd9a05ca3841ce1141b292898b2dd2d3f08286affadf823a7e58df93',
        nodeNames='DummySample1'
    )

#
# Parameter node (simplified version for compatibility)
#

class DummySlicerModuleParameterNode:
    """
    The parameters needed by this module.
    This is a simplified version for compatibility with all Slicer versions.
    """
    def __init__(self):
        self.inputVolume = None
        self.outputVolume = None
        self.threshold = 100.0
        self.invertOutput = False


#
# DummySlicerModuleWidget
#

class DummySlicerModuleWidget(ScriptedLoadableModuleWidget, VTKObservationMixin):
    """Uses ScriptedLoadableModuleWidget base class, available at:
    https://github.com/Slicer/Slicer/blob/main/Base/Python/slicer/ScriptedLoadableModule.py
    """

    def __init__(self, parent=None):
        """Called when the user opens the module the first time and the widget is initialized."""
        ScriptedLoadableModuleWidget.__init__(self, parent)
        VTKObservationMixin.__init__(self)  # needed for parameter node observation
        self.logic = None
        self._parameterNode = None
        self._parameterNodeGuiTag = None

    def setup(self):
        """Called when the user opens the module the first time and the widget is initialized."""
        ScriptedLoadableModuleWidget.setup(self)

        # Load widget from .ui file (created by Qt Designer).
        uiWidget = slicer.util.loadUI(self.resourcePath('UI/DummySlicerModule.ui'))
        self.layout.addWidget(uiWidget)
        self.ui = slicer.util.childWidgetVariables(uiWidget)

        # Set scene in MRML widgets. Make sure that in Qt designer the top-level qMRMLWidget's
        # "mrmlSceneChanged(vtkMRMLScene*)" signal in is connected to each MRML widget's.
        # "setMRMLScene(vtkMRMLScene*)" slot.
        uiWidget.setMRMLScene(slicer.mrmlScene)

        # Create logic class. Logic implements all computations that should be possible to run
        # in batch mode, without a graphical user interface.
        self.logic = DummySlicerModuleLogic()

        # Connections

        # These connections ensure that we update parameter node when scene is closed
        self.addObserver(slicer.mrmlScene, slicer.mrmlScene.StartCloseEvent, self.onSceneStartClose)
        self.addObserver(slicer.mrmlScene, slicer.mrmlScene.EndCloseEvent, self.onSceneEndClose)

        # Buttons
        self.ui.applyButton.connect('clicked(bool)', self.onApplyButton)

        # Make sure parameter node is initialized (needed for module reload)
        self.initializeParameterNode()

    def cleanup(self):
        """Called when the application closes and the module widget is destroyed."""
        pass

    def enter(self):
        """Called each time the user opens this module."""
        # Initialize parameter node if needed
        self.initializeParameterNode()

    def exit(self):
        """Called each time the user opens a different module."""
        pass

    def onSceneStartClose(self, caller, event):
        """Called just before the scene is closed."""
        pass

    def onSceneEndClose(self, caller, event):
        """Called just after the scene is closed."""
        pass

    def initializeParameterNode(self):
        """Ensure parameter node exists."""
        if self._parameterNode is None:
            self._parameterNode = DummySlicerModuleParameterNode()

        # Select default input nodes if nothing is selected yet
        if not self._parameterNode.inputVolume:
            firstVolumeNode = slicer.mrmlScene.GetFirstNodeByClass("vtkMRMLScalarVolumeNode")
            if firstVolumeNode:
                self._parameterNode.inputVolume = firstVolumeNode

    def setParameterNode(self, inputParameterNode):
        """
        Set parameter node.
        """
        self._parameterNode = inputParameterNode
        if self._parameterNode:
            # Note: in the .ui file, a Qt dynamic property called "SlicerParameterName" is set on each
            # ui element that needs to be synchronized with a parameter node property.
            self._parameterNodeGuiTag = self._parameterNode.connectGui(self.ui)
            self.addObserver(self._parameterNode, vtk.vtkCommand.ModifiedEvent, self._checkCanApply)
            self._checkCanApply()

    def _checkCanApply(self, caller=None, event=None):
        if (hasattr(self, 'ui') and 
            self.ui.inputSelector.currentNode() and 
            self.ui.outputSelector.currentNode()):
            self.ui.applyButton.toolTip = _("Compute output volume")
            self.ui.applyButton.enabled = True
        else:
            if hasattr(self, 'ui'):
                self.ui.applyButton.toolTip = _("Select input and output volume nodes")
                self.ui.applyButton.enabled = False

    def onApplyButton(self):
        """Run processing when user clicks "Apply" button."""
        with slicer.util.tryWithErrorDisplay(_("Failed to compute results."), waitCursor=True):
            # Get values from UI controls
            inputVolume = self.ui.inputSelector.currentNode()
            outputVolume = self.ui.outputSelector.currentNode() 
            threshold = self.ui.imageThresholdSlider.value
            invert = self.ui.invertOutputCheckBox.checked
            
            # Update parameter node
            if self._parameterNode:
                self._parameterNode.inputVolume = inputVolume
                self._parameterNode.outputVolume = outputVolume
                self._parameterNode.threshold = threshold
                self._parameterNode.invertOutput = invert
            
            # Compute output
            self.logic.process(inputVolume, outputVolume, threshold, invert)

            # Compute inverted output (if needed)
            if self._parameterNode.invertOutput:
                self.logic.process(self._parameterNode.inputVolume, self._parameterNode.outputVolume,
                                 self._parameterNode.threshold, self._parameterNode.invertOutput)


#
# DummySlicerModuleLogic
#

class DummySlicerModuleLogic(ScriptedLoadableModuleLogic):
    """This class should implement all the actual
    computation done by your module.  The interface
    should be such that other python code can import
    this class and make use of the functionality without
    requiring an instance of the Widget.
    Uses ScriptedLoadableModuleLogic base class, available at:
    https://github.com/Slicer/Slicer/blob/main/Base/Python/slicer/ScriptedLoadableModule.py
    """

    def __init__(self):
        """Called when the logic class is instantiated. Can be used for initializing member variables."""
        ScriptedLoadableModuleLogic.__init__(self)

    def getParameterNode(self):
        return DummySlicerModuleParameterNode()

    def process(self, inputVolume, outputVolume, imageThreshold, invert=False, showResult=True):
        """
        Run the processing algorithm.
        Can be used without GUI widget.
        :param inputVolume: volume to be thresholded
        :param outputVolume: thresholding result
        :param imageThreshold: values above/below this threshold will be set to 0
        :param invert: if True then values above the threshold will be set to 0, otherwise values below are set to 0
        :param showResult: show output volume in slice viewers
        """

        if not inputVolume or not outputVolume:
            raise ValueError("Input or output volume is invalid")

        import time
        startTime = time.time()
        logger.info('Processing started')

        # Compute the thresholded output volume using the "Threshold Scalar Volume" CLI module
        cliParams = {
            'InputVolume': inputVolume.GetID(),
            'OutputVolume': outputVolume.GetID(),
            'ThresholdValue': imageThreshold,
            'ThresholdType': 'Above' if invert else 'Below'
        }

        # Execute CLI module
        cliNode = slicer.cli.run(slicer.modules.thresholdscalarvolume, None, cliParams, wait_for_completion=True, update_display=showResult)
        # We don't need the CLI module node anymore, remove it to not clutter the scene with it
        slicer.mrmlScene.RemoveNode(cliNode)

        stopTime = time.time()
        logger.info(f'Processing completed in {stopTime-startTime:.2f} seconds')


#
# DummySlicerModuleTest
#

class DummySlicerModuleTest(ScriptedLoadableModuleTest):
    """
    This is the test case for your scripted module.
    Uses ScriptedLoadableModuleTest base class, available at:
    https://github.com/Slicer/Slicer/blob/main/Base/Python/slicer/ScriptedLoadableModule.py
    """

    def setUp(self):
        """Do whatever is needed to reset the state - typically a scene clear will be enough."""
        slicer.mrmlScene.Clear()

    def runTest(self):
        """Run as few or as many tests as needed here."""
        self.setUp()
        self.test_DummySlicerModule1()

    def test_DummySlicerModule1(self):
        """Ideally you should have several levels of tests.  At the lowest level
        tests should exercise the functionality of the logic with different inputs
        (both valid and invalid).  At higher levels your tests should emulate the
        way the user would interact with your code and confirm that it still works
        the way you intended.
        One of the most important features of the tests is that it should alert other
        developers when their changes will have an impact on the behavior of your
        module.  For example, if a developer removes a feature that you depend on,
        your test should break so they know that the feature is needed.
        """

        self.delayDisplay("Starting the test")

        # Get/create input data

        import SampleData
        registerSampleData()
        inputVolume = SampleData.downloadSample('DummySample1')
        self.delayDisplay('Loaded test data set')

        inputScalarRange = inputVolume.GetImageData().GetScalarRange()
        self.assertEqual(inputScalarRange[0], 0)
        self.assertEqual(inputScalarRange[1], 695)

        outputVolume = slicer.mrmlScene.AddNewNodeByClass("vtkMRMLScalarVolumeNode")
        threshold = 100

        # Test the module logic

        logic = DummySlicerModuleLogic()

        # Test algorithm with non-inverted threshold
        logic.process(inputVolume, outputVolume, threshold, True)
        outputScalarRange = outputVolume.GetImageData().GetScalarRange()
        self.assertEqual(outputScalarRange[0], inputScalarRange[0])
        self.assertEqual(outputScalarRange[1], threshold)

        # Test algorithm with inverted threshold
        logic.process(inputVolume, outputVolume, threshold, False)
        outputScalarRange = outputVolume.GetImageData().GetScalarRange()
        self.assertEqual(outputScalarRange[0], threshold)
        self.assertEqual(outputScalarRange[1], inputScalarRange[1])

        self.delayDisplay('Test passed')