# Noise Level Gauge Visualizer

A Python script that creates professional gauge visualizations from sound level meter data, displaying dBA values in an easy-to-read semicircular format.

## Overview

This tool processes sound level meter data and generates PNG gauge charts for each measurement. The gauges use a 180° semicircular design with color-coded zones indicating different noise levels from quiet (green) to extremely loud (dark red).

## Input Format

### Data File: `data.txt`

The script expects a CSV file with the following structure:

```
SL4001,Device Serial Number,Date,Time,dBA Value,Unit
07-09-2025,15:02:55,72.60,dBA
07-09-2025,15:02:55,72.50,dBA
07-09-2025,15:02:55,72.60,dBA
...
```

**Column Format:**
- **Column 1**: Date in DD-MM-YYYY format
- **Column 2**: Time in HH:MM:SS format
- **Column 3**: Sound level value (dBA)
- **Column 4**: Unit (dBA)

**Notes:**
- The first line (header) is automatically skipped
- Empty lines are ignored
- Invalid data entries are skipped with error messages

## Output Format

### Generated Files

The script creates PNG gauge visualizations in the `noise_gauges/` directory:

**Filename Format:**
```
gauge_XXX_YYYYMMDD_HHMMSS.png
```

Where:
- `XXX`: Sequential number (001, 002, 003, etc.)
- `YYYYMMDD`: Date from the data entry
- `HHMMSS`: Time from the data entry

**Gauge Features:**
- **180° semicircle** design (upper half only)
- **Color-coded zones**:
  - Green (0-30 dBA): Quiet
  - Yellow (30-50 dBA): Moderate
  - Orange (50-70 dBA): Loud
  - Red (70-90 dBA): Very Loud
  - Dark Red (90-120 dBA): Extremely Loud
- **Needle indicator** showing exact dBA value
- **Value display** showing the numerical dBA reading
- **Timestamp** from the original data
- **Transparent background** for easy overlay

## Installation

### Prerequisites
- Python 3.12 or higher
- Virtual environment tool

### Setup
```bash
# Create virtual environment
python -m venv noise

# Activate virtual environment
source noise/bin/activate  # On Linux/Mac
# or
noise\\Scripts\\activate     # On Windows

# Install dependencies
pip install -r requirements.txt
```

### Dependencies
- matplotlib>=3.5.0
- numpy>=1.21.0

## Usage

### Basic Usage
```bash
# Activate virtual environment
source noise/bin/activate

# Run the visualizer
python noise_visualizer.py
```

### Output
The script will:
1. Read `data.txt` and process all valid entries
2. Create a `noise_gauges/` directory
3. Generate PNG gauge files for the first 10 entries
4. Display progress information during processing

**Example Output:**
```
Processing 10826 data entries...
DEBUG: Processing line 1/10: 07-09-2025,15:02:55, 72.60, dBA
DEBUG: Creating gauge 1/10: 72.6 dBA at 15:02:55
DEBUG: Figure saved successfully!
...
Completed! Generated 10 gauge visualizations in 'noise_gauges' directory
```

## Configuration

### Color Zones
Modify the `thresholds` and `colors` arrays in `noise_visualizer.py`:

```python
colors = ['green', 'yellow', 'orange', 'red', 'darkred']
thresholds = [30, 50, 70, 90, 120]  # dBA thresholds
```

### Processing Limit
To process more than 10 entries, modify line 126 in `noise_visualizer.py`:

```python
# Change from:
for i, line in enumerate(data_lines[:10]):  # First 10 only

# To:
for i, line in enumerate(data_lines[:100]):  # First 100 entries
```

### Gauge Appearance
- **Size**: Modify `figsize=(8, 6)` for different dimensions
- **DPI**: Change `dpi=150` for higher/lower resolution
- **Background**: Set `facecolor='white'` for non-transparent background

## Troubleshooting

### WSL Issues
If running on Windows Subsystem for Linux (WSL), the script automatically uses the 'Agg' backend to avoid display issues.

### Memory Issues
For large datasets, process in smaller batches by modifying the slice in the main loop.

### Invalid Data
The script automatically skips invalid lines and displays error messages:
```
Error parsing line: 07-09-2025,15:02:55,invalid,dBA - Error message
```

## File Structure

```
noise-gauge/
├── data.txt              # Input data file
├── noise_visualizer.py   # Main script
├── requirements.txt      # Python dependencies
├── noise/               # Virtual environment
├── noise_gauges/        # Output directory (generated)
│   ├── gauge_001_20250907_150255.png
│   ├── gauge_002_20250907_150255.png
│   └── ...
└── README.md            # This file
```

## License

This project is provided as-is for educational and personal use.

## Support

For issues or questions about the noise gauge visualizer, please check the troubleshooting section or examine the debug output for detailed information about the processing steps.
