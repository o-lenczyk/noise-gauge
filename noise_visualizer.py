#!/usr/bin/env python3
"""
Noise Level Data Visualizer
Creates gauge visualizations for dBA values from the sound level meter data.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for WSL
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Wedge
import numpy as np
import os
from datetime import datetime
import time

def parse_data_line(line):
    """Parse a single data line and return timestamp and dBA value."""
    try:
        parts = line.strip().split(',')
        if len(parts) >= 4:
            date_str = parts[0]
            time_str = parts[1]
            value_str = parts[2]
            unit = parts[3]

            # Parse timestamp
            timestamp = datetime.strptime(f"{date_str},{time_str}", "%d-%m-%Y,%H:%M:%S")

            # Parse dBA value
            dba_value = float(value_str)

            return timestamp, dba_value, unit
    except (ValueError, IndexError) as e:
        print(f"Error parsing line: {line.strip()} - {e}")
    return None, None, None

def create_gauge_chart(dba_value, timestamp, output_path):
    """Create a gauge chart for a single dBA value."""
    print(f"DEBUG: Starting create_gauge_chart for {dba_value} dBA")

    # Gauge parameters
    print("DEBUG: Creating matplotlib figure with transparent background...")
    fig, ax = plt.subplots(figsize=(8, 6), facecolor='none')
    print("DEBUG: Setting up axes...")
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_facecolor('none')  # Make axes background transparent

    # Define color zones for different noise levels (180-degree semicircle)
    print("DEBUG: Setting up color zones...")
    #colors = ['green', 'yellow', 'orange', 'red', 'darkred']
    colors = ['darkred', 'red', 'orange', 'yellow', 'green']
    thresholds = [110, 90, 70, 50, 30]  # dBA thresholds: quiet, moderate, loud, very loud, extremely loud

    # Create gauge background (180-degree semicircle: from 0° to 180° - upper half only)
    print("DEBUG: Creating gauge background wedges...")
    for i in range(len(colors)):
        print(f"DEBUG: Creating wedge {i+1}/{len(colors)}...")
        # Create upper semicircle: 0° (right) to 180° (left)
        # This ensures only the upper half is visible
        start_angle = i * 36  # Start from right side (0°)
        end_angle = (i + 1) * 36  # End angle

        wedge = Wedge((0, 0), 1.2, start_angle, end_angle, width=0.4,
                     facecolor=colors[i], edgecolor='black', linewidth=2)
        ax.add_patch(wedge)
        print(f"DEBUG: Added wedge {i+1}")

    # Calculate needle angle (0-120 dBA range, mapped to 0° to 180° for upper semicircle)
    print("DEBUG: Calculating needle angle...")
    max_dba = 120
    angle_range = 180  # degrees
    # Map dBA value to angle: 0 dBA = 180° (left, quiet), 60 dBA = 90° (top, loud), 120 dBA = 0° (right, extremely loud)
    angle = 180 - (dba_value / max_dba * angle_range)
    print(f"DEBUG: Needle angle calculated: {angle}")

    # Draw needle
    print("DEBUG: Drawing needle...")
    needle_length = 0.9
    needle_x = needle_length * np.cos(np.radians(angle))
    needle_y = needle_length * np.sin(np.radians(angle))

    ax.plot([0, needle_x], [0, needle_y], 'k-', linewidth=4)
    ax.plot(needle_x, needle_y, 'ko', markersize=8)
    print("DEBUG: Needle drawn")

    # Add center circle
    print("DEBUG: Adding center circle...")
    center_circle = patches.Circle((0, 0), 0.1, facecolor='black')
    ax.add_patch(center_circle)
    print("DEBUG: Center circle added")

    # Add value text
    print("DEBUG: Adding value text...")
    ax.text(0, 0.3, f'{dba_value:.1f} dBA',
            ha='center', va='center', fontsize=24, fontweight='bold')
    print("DEBUG: Value text added")

    # Add timestamp
    print("DEBUG: Adding timestamp...")
    ax.text(0, -0.4, timestamp.strftime('%d-%m-%Y %H:%M:%S'),
            ha='center', va='center', fontsize=12, alpha=0.7)
    print("DEBUG: Timestamp added")

    # Add noise level labels (positioned along 180-degree semicircle)
    print("DEBUG: Adding noise level labels...")
    #labels = ['Quiet', 'Moderate', 'Loud', 'Very Loud', 'Extremely Loud']
    labels = ['Extremely Loud', 'Very Loud', 'Loud', 'Moderate', 'Quiet']
    for i, label in enumerate(labels):
        print(f"DEBUG: Adding label {i+1}/{len(labels)}: {label}")
        # Position labels along semicircle: 0° to 180° (right to left)
        angle = (i * 36) + 18  # Center of each segment
        x = 1.0 * np.cos(np.radians(angle))
        y = 1.0 * np.sin(np.radians(angle))
        ax.text(x, y, label, ha='center', va='center', fontsize=10, fontweight='bold')
    print("DEBUG: All labels added")

    # Title removed as requested
    print("DEBUG: Title skipped (removed as requested)")

    print("DEBUG: Applying tight layout...")
    plt.tight_layout()
    print("DEBUG: Saving figure with transparent background...")
    plt.savefig(output_path, dpi=150, bbox_inches='tight', transparent=True)
    print("DEBUG: Figure saved successfully!")
    plt.close()
    print("DEBUG: Figure closed")

def main():
    """Main function to process data and create visualizations."""

    # Create output directory
    output_dir = 'noise_gauges'
    os.makedirs(output_dir, exist_ok=True)

    # Read and process data
    data_file = 'data.txt'

    if not os.path.exists(data_file):
        print(f"Error: {data_file} not found!")
        return

    with open(data_file, 'r') as f:
        lines = f.readlines()

    # Skip header line
    data_lines = [line for line in lines if not line.startswith('SL400')]

    print(f"Processing {len(data_lines)} data entries...")

    # Process first 10 entries
    for i, line in enumerate(data_lines[:10]):
        print(f"DEBUG: Processing line {i+1}/10: {line.strip()}")
        timestamp, dba_value, unit = parse_data_line(line)

        if dba_value is not None:
            output_filename = f'gauge_{i+1:03d}_{timestamp.strftime("%Y%m%d_%H%M%S")}.png'
            output_path = os.path.join(output_dir, output_filename)

            print(f"DEBUG: Creating gauge {i+1}/10: {dba_value:.1f} dBA at {timestamp.strftime('%H:%M:%S')}")
            print(f"DEBUG: Output path: {output_path}")

            create_gauge_chart(dba_value, timestamp, output_path)
            print(f"DEBUG: Completed gauge {i+1}/10")
        else:
            print(f"DEBUG: Skipping invalid line {i+1}: {line.strip()}")

    print(f"\nCompleted! Generated {min(10, len(data_lines))} gauge visualizations in '{output_dir}' directory")

if __name__ == "__main__":
    main()
