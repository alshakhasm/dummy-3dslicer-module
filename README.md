# DummySlicerModule

A template/dummy module for 3D Slicer demonstrating proper module structure and functionality.

## Overview

This module serves as a complete example and template for creating 3D Slicer modules. It implements a simple image thresholding operation while demonstrating all the key components required for a production-ready Slicer module.

## Features

- **Basic Image Processing**: Simple threshold operation on scalar volumes
- **Modern Slicer Architecture**: Uses parameter nodes and proper GUI/logic separation
- **Full GUI Interface**: Complete user interface with input/output selectors and parameter controls
- **Comprehensive Testing**: Unit tests and validation framework
- **Proper Documentation**: Complete documentation and code comments
- **Internationalization Support**: Ready for translation to other languages

## Module Structure

```
DummySlicerModule/
├── DummySlicerModule.py          # Main module file with all classes
├── CMakeLists.txt                # Build configuration
├── Resources/                    # Module resources
│   ├── Icons/                   # Module icon files
│   │   └── DummySlicerModule_icon_placeholder.txt
│   └── UI/                      # Qt Designer UI files
│       └── DummySlicerModule.ui
├── Testing/                     # Test files and configuration
│   ├── CMakeLists.txt
│   └── Python/
│       ├── CMakeLists.txt
│       └── DummySlicerModuleTest.py
└── README.md                    # This file
```

## Installation

### Method 1: Direct Loading (Development)

1. Copy the `DummySlicerModule` folder to your 3D Slicer modules directory
2. Open 3D Slicer
3. Go to **Edit → Application Settings → Modules**
4. Add the path containing the `DummySlicerModule` folder to "Additional module paths"
5. Restart Slicer or reload modules

### Method 2: Extension Development

1. Create a Slicer extension containing this module
2. Follow the [Slicer Extension Development Guide](https://slicer.readthedocs.io/en/latest/developer_guide/extensions.html)
3. Build and install the extension

## Usage

1. Open 3D Slicer and navigate to **Modules → Examples → Dummy Slicer Module**
2. Load a scalar volume (or use sample data)
3. Select the input volume in the "Input volume" dropdown
4. Select or create an output volume in the "Output volume" dropdown
5. Adjust parameters in the "Advanced" section:
   - **Threshold**: Set the threshold value (default: 100)
   - **Invert output**: Choose whether to threshold above or below the value
6. Click **Apply** to run the processing

## Technical Details

### Module Classes

#### `DummySlicerModule`
Main module class that handles registration and initialization.

#### `DummySlicerModuleWidget` 
GUI widget class that manages the user interface and user interactions.

#### `DummySlicerModuleLogic`
Logic class that implements the actual image processing algorithms.

#### `DummySlicerModuleParameterNode`
Parameter node wrapper that handles parameter storage and management.

#### `DummySlicerModuleTest`
Test class with comprehensive unit tests for module validation.

### Key Features

- **Parameter Node Architecture**: Uses modern Slicer parameter node system for state management
- **GUI/Logic Separation**: Clear separation between GUI and processing logic
- **Error Handling**: Comprehensive error handling and validation
- **Logging**: Proper logging throughout the module
- **Internationalization**: Ready for translation with Qt's translation system

## Development

### Prerequisites

- 3D Slicer (version 5.0 or later recommended)
- Basic understanding of Python and Qt
- Familiarity with VTK and MRML (helpful but not required)

### Customizing the Module

1. **Rename the module**: Replace all instances of "DummySlicerModule" with your module name
2. **Update metadata**: Modify title, categories, contributors, and help text in the main class
3. **Implement your algorithm**: Replace the threshold logic with your processing algorithm
4. **Update GUI**: Modify the UI file to match your parameter requirements
5. **Add parameters**: Extend the parameter node class with your specific parameters
6. **Update tests**: Modify tests to validate your specific functionality

### Adding New Parameters

To add a new parameter:

1. Add it to the `DummySlicerModuleParameterNode` class:
```python
newParameter: float = 0.5
```

2. Add corresponding GUI elements in the UI file

3. Set the `SlicerParameterName` property in Qt Designer to match the parameter name

4. Update the processing logic to use the new parameter

### Testing

Run the included tests:

```python
# In Slicer Python console
import DummySlicerModule
testCase = DummySlicerModule.DummySlicerModuleTest()
testCase.runTest()
```

## API Reference

### DummySlicerModuleLogic.process()

```python
def process(self, 
           inputVolume: slicer.vtkMRMLScalarVolumeNode,
           outputVolume: slicer.vtkMRMLScalarVolumeNode,
           imageThreshold: float = 100.0,
           invert: bool = False,
           showResult: bool = True) -> None:
```

**Parameters:**
- `inputVolume`: Input scalar volume node
- `outputVolume`: Output scalar volume node
- `imageThreshold`: Threshold value for processing
- `invert`: Whether to invert the threshold logic
- `showResult`: Whether to display the result in slice viewers

## Troubleshooting

### Common Issues

1. **Module not appearing**: Check that the module path is correctly added to Slicer settings
2. **Import errors**: Ensure all dependencies are available in the Slicer Python environment
3. **GUI not loading**: Verify the UI file path and format are correct
4. **Tests failing**: Check that sample data is available and Slicer environment is properly set up

### Debugging

Enable debug logging:
```python
import logging
logging.getLogger('DummySlicerModule').setLevel(logging.DEBUG)
```

## Contributing

To contribute to this template:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add appropriate tests
5. Submit a pull request

## License

This module template is provided under the Apache 2.0 license. See the individual files for specific licensing information.

## Acknowledgments

This module template is based on the standard 3D Slicer module templates and incorporates best practices from the Slicer community.

## References

- [3D Slicer Documentation](https://slicer.readthedocs.io/)
- [Slicer Module Development Guide](https://slicer.readthedocs.io/en/latest/developer_guide/modules/index.html)
- [Slicer Script Repository](https://slicer.readthedocs.io/en/latest/developer_guide/script_repository.html)
- [Slicer GitHub Repository](https://github.com/Slicer/Slicer)

## Version History

- v1.0: Initial template creation with basic functionality
- Future versions will include additional features and improvements

---

**Note**: This is a template/dummy module intended for educational and development purposes. For production use, implement proper algorithms and add comprehensive error handling and validation.