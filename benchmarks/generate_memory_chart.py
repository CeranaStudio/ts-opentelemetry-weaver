#!/usr/bin/env python3
"""
Memory Comparison Chart Generator
Generates a detailed memory usage comparison chart for TypeScript compilation
with and without ts-otel-weaver instrumentation.
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read data from CSV
df = pd.read_csv("benchmark_latest_summary.csv")

# Extract data
variants = df["Variant"].tolist()
max_rss = df["Max RSS (MB)"].tolist()
tsc_memory = df["TSC Memory (MB)"].tolist()

# Calculate differences
max_rss_diff = ((max_rss[1] - max_rss[0]) / max_rss[0]) * 100
tsc_memory_diff = ((tsc_memory[1] - tsc_memory[0]) / tsc_memory[0]) * 100

# Create figure with subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Memory Usage Comparison: tsc-otel-instrumentation Impact', 
             fontsize=16, fontweight='bold', y=1.02)

# Color scheme
colors = ['#4CAF50', '#FF9800']  # Green for OFF, Orange for ON

# ========= Chart 1: Bar Chart Comparison =========
x = np.arange(len(variants))
width = 0.35

bars1 = ax1.bar(x - width/2, max_rss, width, label='Max RSS', 
                color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
bars2 = ax1.bar(x + width/2, tsc_memory, width, label='TSC Memory', 
                color=colors, alpha=0.6, edgecolor='black', linewidth=1.2)

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f} MB',
                ha='center', va='bottom', fontsize=9, fontweight='bold')

ax1.set_xlabel('Configuration', fontsize=12, fontweight='bold')
ax1.set_ylabel('Memory (MB)', fontsize=12, fontweight='bold')
ax1.set_title('Absolute Memory Consumption', fontsize=13, fontweight='bold', pad=15)
ax1.set_xticks(x)
ax1.set_xticklabels(variants, fontsize=11)
ax1.legend(fontsize=11, framealpha=0.9, loc='upper left')
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.set_axisbelow(True)

# ========= Chart 2: Percentage Increase =========
categories = ['Max RSS', 'TSC Memory']
increases = [max_rss_diff, tsc_memory_diff]

bars = ax2.barh(categories, increases, color=['#2196F3', '#9C27B0'], 
                alpha=0.8, edgecolor='black', linewidth=1.2)

# Add percentage labels
for i, (bar, val) in enumerate(zip(bars, increases)):
    ax2.text(val + 0.5, i, f'+{val:.1f}%', 
            va='center', fontsize=11, fontweight='bold')

ax2.set_xlabel('Overhead (%)', fontsize=12, fontweight='bold')
ax2.set_title('Memory Overhead (Weaver ON vs OFF)', fontsize=13, fontweight='bold', pad=15)
ax2.set_xlim(0, max(increases) * 1.2)
ax2.grid(axis='x', alpha=0.3, linestyle='--')
ax2.set_axisbelow(True)

# Add a subtle background color
ax2.set_facecolor('#f8f9fa')
ax1.set_facecolor('#f8f9fa')

plt.tight_layout()
plt.savefig("memory_comparison.png", dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
print("✅ Memory comparison chart saved: memory_comparison.png")

# ========= Generate a detailed comparison chart =========
fig2, ax = plt.subplots(figsize=(10, 8.5))

# Grouped bar chart with both metrics side by side
x = np.arange(len(variants))
width = 0.35

bars1 = ax.bar(x - width/2, max_rss, width, label='Max RSS (MB)', 
              color='#3F51B5', alpha=0.85, edgecolor='black', linewidth=1.5)
bars2 = ax.bar(x + width/2, tsc_memory, width, label='TSC Memory (MB)', 
              color='#009688', alpha=0.85, edgecolor='black', linewidth=1.5)

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.1f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')

# Add overhead annotations
ax.annotate(f'Max RSS: +{max_rss_diff:.1f}%', 
           xy=(1, max_rss[1]), xytext=(1.3, max_rss[1] + 20),
           arrowprops=dict(arrowstyle='->', color='red', lw=2),
           fontsize=11, fontweight='bold', color='red',
           bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

ax.annotate(f'TSC Memory: +{tsc_memory_diff:.1f}%', 
           xy=(1, tsc_memory[1]), xytext=(1.3, tsc_memory[1] - 30),
           arrowprops=dict(arrowstyle='->', color='red', lw=2),
           fontsize=11, fontweight='bold', color='red',
           bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

ax.set_xlabel('Configuration', fontsize=13, fontweight='bold')
ax.set_ylabel('Memory Usage (MB)', fontsize=13, fontweight='bold')
ax.set_title('Detailed Memory Usage Analysis\nts-otel-weaver Compilation Overhead', 
            fontsize=15, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(variants, fontsize=12, fontweight='bold')
# Move legend to upper center outside the plot area to avoid blocking bars
ax.legend(fontsize=12, framealpha=0.95, loc='upper center', 
         bbox_to_anchor=(0.5, -0.08), ncol=2,
         edgecolor='black', fancybox=True, shadow=True)
ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=1)
ax.set_axisbelow(True)
ax.set_facecolor('#f5f5f5')
ax.set_ylim(0, max(max_rss + tsc_memory) * 1.15)

plt.tight_layout()
plt.savefig("memory_detailed_comparison.png", dpi=300, bbox_inches='tight',
           facecolor='white', edgecolor='none')
print("✅ Detailed memory comparison chart saved: memory_detailed_comparison.png")

# ========= Generate a simple clean chart for README =========
fig3, ax = plt.subplots(figsize=(10, 7))

categories = ['Max RSS\n(System Memory)', 'TSC Memory\n(Compiler Memory)']
baseline = [max_rss[0], tsc_memory[0]]
instrumented = [max_rss[1], tsc_memory[1]]

x = np.arange(len(categories))
width = 0.35

bars1 = ax.bar(x - width/2, baseline, width, label='Baseline', 
              color='#4CAF50', alpha=0.9, edgecolor='black', linewidth=1.5)
bars2 = ax.bar(x + width/2, instrumented, width, label='Tsc-otel-instrumentation', 
              color='#F44336', alpha=0.9, edgecolor='black', linewidth=1.5)

# Add values and percentages
for i, (b1, b2) in enumerate(zip(bars1, bars2)):
    # Baseline value
    height1 = b1.get_height()
    ax.text(b1.get_x() + b1.get_width()/2., height1,
           f'{height1:.1f}MB',
           ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # Instrumented value
    height2 = b2.get_height()
    ax.text(b2.get_x() + b2.get_width()/2., height2,
           f'{height2:.1f}MB',
           ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # Percentage difference
    diff_pct = ((height2 - height1) / height1) * 100
    ax.text(b2.get_x() + b2.get_width()/2., height2 + 15,
           f'(+{diff_pct:.1f}%)',
           ha='center', va='bottom', fontsize=9, color='red', fontweight='bold')

ax.set_ylabel('Memory Usage (MB)', fontsize=13, fontweight='bold')
ax.set_title('Memory Overhead: TypeScript Compilation with tsc-otel-instrumentation', 
            fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=11)
ax.legend(fontsize=11, framealpha=0.95, loc='upper left', edgecolor='black')
ax.grid(axis='y', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)
ax.set_ylim(0, max(instrumented) * 1.15)

plt.tight_layout()
plt.savefig("memory_simple_comparison.png", dpi=300, bbox_inches='tight',
           facecolor='white', edgecolor='none')
print("✅ Simple memory comparison chart saved: memory_simple_comparison.png")

plt.close('all')

# Print summary
print("\n" + "="*50)
print("📊 Memory Analysis Summary")
print("="*50)
print(f"Max RSS (System Memory):")
print(f"  Baseline:     {max_rss[0]:.2f} MB")
print(f"  Instrumented: {max_rss[1]:.2f} MB")
print(f"  Overhead:     +{max_rss[1] - max_rss[0]:.2f} MB (+{max_rss_diff:.1f}%)")
print()
print(f"TSC Memory (Compiler Memory):")
print(f"  Baseline:     {tsc_memory[0]:.2f} MB")
print(f"  Instrumented: {tsc_memory[1]:.2f} MB")
print(f"  Overhead:     +{tsc_memory[1] - tsc_memory[0]:.2f} MB (+{tsc_memory_diff:.1f}%)")
print("="*50)

