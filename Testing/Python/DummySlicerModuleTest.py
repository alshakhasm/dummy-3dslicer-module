#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Additional test file for DummySlicerModule

This file contains additional unit tests for the DummySlicerModule.
It can be used to test specific functionality independently of the main module tests.
"""

import unittest
import logging
import os
import tempfile
import shutil

import vtk
import slicer
from slicer.ScriptedLoadableModule import *

# Set up logging
logger = logging.getLogger(__name__)


class DummySlicerModuleTest(ScriptedLoadableModuleTest):
    """
    Additional test case for DummySlicerModule.
    This class provides extended testing functionality beyond the basic tests
    included in the main module file.
    """

    def setUp(self):
        """Set up test environment."""
        slicer.mrmlScene.Clear()
        self.tempDir = tempfile.mkdtemp()
        logger.info(f"Test setup complete. Temp dir: {self.tempDir}")

    def tearDown(self):
        """Clean up after tests."""
        if os.path.exists(self.tempDir):
            shutil.rmtree(self.tempDir)
        slicer.mrmlScene.Clear()

    def runTest(self):
        """Run all test methods."""
        self.setUp()
        self.test_ModuleLoading()
        self.test_ParameterValidation()
        self.test_ProcessingFunctionality()
        self.tearDown()

    def test_ModuleLoading(self):
        """Test that the module loads correctly."""
        self.delayDisplay("Testing module loading", 100)
        
        # Test that the module can be imported
        try:
            import DummySlicerModule
            self.assertTrue(True, "Module imported successfully")
        except ImportError as e:
            self.fail(f"Failed to import module: {str(e)}")

        # Test that the logic class can be instantiated
        try:
            logic = DummySlicerModule.DummySlicerModuleLogic()
            self.assertIsNotNone(logic, "Logic class instantiated successfully")
        except Exception as e:
            self.fail(f"Failed to instantiate logic class: {str(e)}")

        self.delayDisplay("Module loading test passed", 100)

    def test_ParameterValidation(self):
        """Test parameter validation functionality."""
        self.delayDisplay("Testing parameter validation", 100)
        
        # Import the module
        import DummySlicerModule
        
        # Create logic instance
        logic = DummySlicerModule.DummySlicerModuleLogic()
        
        # Test with invalid input (None values)
        with self.assertRaises(ValueError):
            logic.process(None, None, 100.0, False, False)
            
        # Create test volumes
        inputVolume = self.createTestVolume("TestInput")
        outputVolume = self.createTestVolume("TestOutput")
        
        # Test with valid parameters
        try:
            logic.process(inputVolume, outputVolume, 100.0, False, False)
            self.assertTrue(True, "Valid parameters processed successfully")
        except Exception as e:
            self.fail(f"Processing failed with valid parameters: {str(e)}")

        self.delayDisplay("Parameter validation test passed", 100)

    def test_ProcessingFunctionality(self):
        """Test the core processing functionality."""
        self.delayDisplay("Testing processing functionality", 100)
        
        # Import the module
        import DummySlicerModule
        
        # Create logic instance
        logic = DummySlicerModule.DummySlicerModuleLogic()
        
        # Create test volumes with known data
        inputVolume = self.createTestVolumeWithData()
        outputVolume = slicer.mrmlScene.AddNewNodeByClass("vtkMRMLScalarVolumeNode")
        outputVolume.SetName("TestOutput")
        
        # Test thresholding functionality
        threshold = 50.0
        logic.process(inputVolume, outputVolume, threshold, False, False)
        
        # Verify that processing occurred
        outputImageData = outputVolume.GetImageData()
        self.assertIsNotNone(outputImageData, "Output volume contains image data")
        
        # Check that dimensions are preserved
        inputDims = inputVolume.GetImageData().GetDimensions()
        outputDims = outputImageData.GetDimensions()
        self.assertEqual(inputDims, outputDims, "Output dimensions match input dimensions")

        self.delayDisplay("Processing functionality test passed", 100)

    def createTestVolume(self, name="TestVolume"):
        """Create a test volume node."""
        volumeNode = slicer.mrmlScene.AddNewNodeByClass("vtkMRMLScalarVolumeNode")
        volumeNode.SetName(name)
        
        # Create a simple image data
        imageData = vtk.vtkImageData()
        imageData.SetDimensions(10, 10, 10)
        imageData.AllocateScalars(vtk.VTK_UNSIGNED_CHAR, 1)
        imageData.GetPointData().GetScalars().FillComponent(0, 128)  # Fill with value 128
        
        volumeNode.SetAndObserveImageData(imageData)
        volumeNode.CreateDefaultDisplayNodes()
        
        return volumeNode

    def createTestVolumeWithData(self):
        """Create a test volume with structured data."""
        volumeNode = slicer.mrmlScene.AddNewNodeByClass("vtkMRMLScalarVolumeNode")
        volumeNode.SetName("TestVolumeWithData")
        
        # Create image data with gradient values
        imageData = vtk.vtkImageData()
        imageData.SetDimensions(20, 20, 20)
        imageData.AllocateScalars(vtk.VTK_UNSIGNED_SHORT, 1)
        
        # Fill with gradient data
        scalars = imageData.GetPointData().GetScalars()
        for i in range(scalars.GetNumberOfTuples()):
            value = (i * 100) % 256  # Create gradient from 0 to 255
            scalars.SetValue(i, value)
        
        volumeNode.SetAndObserveImageData(imageData)
        volumeNode.CreateDefaultDisplayNodes()
        
        return volumeNode


if __name__ == "__main__":
    # This allows the test to be run from the command line
    unittest.main()