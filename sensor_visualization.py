import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from matplotlib.patches import Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# Create figure with subplots
fig = plt.figure(figsize=(16, 12))

# ===== SUBPLOT 1: 3D VIEW =====
ax1 = fig.add_subplot(2, 2, 1, projection='3d')

# Draw conveyor belt surface
belt_length = 4
belt_width = 1.5
x_belt = np.linspace(-belt_length/2, belt_length/2, 50)
y_belt = np.linspace(-belt_width/2, belt_width/2, 20)
X_belt, Y_belt = np.meshgrid(x_belt, y_belt)
Z_belt = np.zeros_like(X_belt) - 0.5  # Belt at z = -0.5

# Draw belt with slight transparency
ax1.plot_surface(X_belt, Y_belt, Z_belt, alpha=0.3, color='gray', label='Conveyor Belt')

# Draw belt edges
ax1.plot(x_belt, [belt_width/2]*len(x_belt), Z_belt[0,:], 'k-', linewidth=2)
ax1.plot(x_belt, [-belt_width/2]*len(x_belt), Z_belt[0,:], 'k-', linewidth=2)

# Sensor position on belt (center, slightly above)
sensor_x, sensor_y, sensor_z = 0, 0, -0.3
sensor_size = 0.3

# Draw sensor as a cube
vertices = [
    [sensor_x - sensor_size/2, sensor_y - sensor_size/2, sensor_z - sensor_size/2],
    [sensor_x + sensor_size/2, sensor_y - sensor_size/2, sensor_z - sensor_size/2],
    [sensor_x + sensor_size/2, sensor_y + sensor_size/2, sensor_z - sensor_size/2],
    [sensor_x - sensor_size/2, sensor_y + sensor_size/2, sensor_z - sensor_size/2],
    [sensor_x - sensor_size/2, sensor_y - sensor_size/2, sensor_z + sensor_size/2],
    [sensor_x + sensor_size/2, sensor_y - sensor_size/2, sensor_z + sensor_size/2],
    [sensor_x + sensor_size/2, sensor_y + sensor_size/2, sensor_z + sensor_size/2],
    [sensor_x - sensor_size/2, sensor_y + sensor_size/2, sensor_z + sensor_size/2],
]

# Draw sensor as red cube
faces = [
    [vertices[0], vertices[1], vertices[5], vertices[4]],
    [vertices[2], vertices[3], vertices[7], vertices[6]],
    [vertices[0], vertices[3], vertices[7], vertices[4]],
    [vertices[1], vertices[2], vertices[6], vertices[5]],
    [vertices[0], vertices[1], vertices[2], vertices[3]],
    [vertices[4], vertices[5], vertices[6], vertices[7]],
]
ax1.add_collection3d(Poly3DCollection(faces, alpha=0.7, facecolor='red', edgecolor='darkred', linewidth=2))

# Draw coordinate axes on sensor (X, Y, Z)
axis_length = 0.6
# X-axis (red) - tilted
ax1.quiver(sensor_x, sensor_y, sensor_z,
           axis_length*np.cos(np.radians(16.3)), 0, -axis_length*np.sin(np.radians(16.3)),
           color='red', arrow_length_ratio=0.2, linewidth=2.5, label='X-axis')
# Y-axis (green)
ax1.quiver(sensor_x, sensor_y, sensor_z,
           0, axis_length, 0,
           color='green', arrow_length_ratio=0.2, linewidth=2.5, label='Y-axis')
# Z-axis (blue)
ax1.quiver(sensor_x, sensor_y, sensor_z,
           axis_length*np.sin(np.radians(16.3)), 0, axis_length*np.cos(np.radians(16.3)),
           color='blue', arrow_length_ratio=0.2, linewidth=2.5, label='Z-axis')

# Draw gravity vector (large black arrow pointing down)
ax1.quiver(sensor_x, sensor_y, sensor_z, 0, 0, -1.2,
           color='black', arrow_length_ratio=0.25, linewidth=3, label='Gravity (9.81 m/s2)')

# Draw belt motion direction (arrow along x-axis)
ax1.quiver(-belt_length/2.5, 0, -0.5, 1.5, 0, 0,
           color='purple', arrow_length_ratio=0.25, linewidth=3, label='Belt Motion')

ax1.set_xlabel('X (m)', fontsize=10, fontweight='bold')
ax1.set_ylabel('Y (m)', fontsize=10, fontweight='bold')
ax1.set_zlabel('Z (m)', fontsize=10, fontweight='bold')
ax1.set_title('3D View: Sensor on Conveyor Belt', fontsize=12, fontweight='bold')
ax1.set_xlim([-2.5, 2.5])
ax1.set_ylim([-1, 1])
ax1.set_zlim([-1.5, 1])
ax1.legend(loc='upper left', fontsize=9)
ax1.view_init(elev=20, azim=45)

# ===== SUBPLOT 2: SIDE VIEW (XZ plane) =====
ax2 = fig.add_subplot(2, 2, 2)

# Draw belt (side view)
ax2.fill_between(x_belt, -0.6, -0.4, color='gray', alpha=0.5, label='Belt')
ax2.plot(x_belt, [-0.5]*len(x_belt), 'k-', linewidth=2)

# Draw sensor (side view - tilted)
sensor_size_2d = 0.15
tilt_angle = np.radians(16.3)
# Tilted rectangle
rect_x = [sensor_x - sensor_size_2d*np.cos(tilt_angle),
          sensor_x + sensor_size_2d*np.cos(tilt_angle),
          sensor_x + sensor_size_2d*np.cos(tilt_angle) - sensor_size_2d*np.sin(tilt_angle),
          sensor_x - sensor_size_2d*np.cos(tilt_angle) - sensor_size_2d*np.sin(tilt_angle)]
rect_z = [sensor_z - sensor_size_2d*np.sin(tilt_angle),
          sensor_z + sensor_size_2d*np.sin(tilt_angle),
          sensor_z + sensor_size_2d*np.sin(tilt_angle) + sensor_size_2d*np.cos(tilt_angle),
          sensor_z - sensor_size_2d*np.sin(tilt_angle) + sensor_size_2d*np.cos(tilt_angle)]
ax2.fill(rect_x, rect_z, color='red', alpha=0.7, edgecolor='darkred', linewidth=2, label='Sensor')

# Draw X-axis (tilted 16.3 from vertical)
ax2.arrow(sensor_x, sensor_z, 0.6*np.cos(tilt_angle), -0.6*np.sin(tilt_angle),
          head_width=0.08, head_length=0.08, fc='red', ec='red', linewidth=2)
ax2.text(sensor_x + 0.7*np.cos(tilt_angle), sensor_z - 0.7*np.sin(tilt_angle),
         'X-axis\n(96% gravity)', fontsize=10, fontweight='bold', color='red', ha='left')

# Draw Z-axis (mostly vertical)
ax2.arrow(sensor_x, sensor_z, 0.6*np.sin(tilt_angle), 0.6*np.cos(tilt_angle),
          head_width=0.08, head_length=0.08, fc='blue', ec='blue', linewidth=2)
ax2.text(sensor_x + 0.3, sensor_z + 0.7, 'Z-axis\n(0.8% gravity)',
         fontsize=10, fontweight='bold', color='blue', ha='left')

# Draw gravity (straight down)
ax2.arrow(sensor_x - 0.5, sensor_z, 0, -1.0,
          head_width=0.1, head_length=0.1, fc='black', ec='black', linewidth=3)
ax2.text(sensor_x - 0.7, sensor_z - 0.5, 'Gravity\n9.81 m/s2',
         fontsize=11, fontweight='bold', color='black')

# Draw belt motion arrow
ax2.arrow(-1.8, -0.5, 0.8, 0, head_width=0.1, head_length=0.1,
          fc='purple', ec='purple', linewidth=2.5)
ax2.text(-1.2, -0.75, 'Belt Motion', fontsize=10, fontweight='bold', color='purple')

# Draw angle annotation
angle_arc = Arc((sensor_x, sensor_z), 0.5, 0.5, angle=0, theta1=90-16.3, theta2=90,
                color='orange', linewidth=2)
ax2.add_patch(angle_arc)
ax2.text(sensor_x + 0.15, sensor_z + 0.3, '16.3 deg', fontsize=10, fontweight='bold',
         color='orange', bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

ax2.set_xlim([-2.5, 2.5])
ax2.set_ylim([-1.8, 0.5])
ax2.set_aspect('equal')
ax2.set_xlabel('X Direction (Belt Motion) →', fontsize=11, fontweight='bold')
ax2.set_ylabel('Z Direction (Vertical) ↑', fontsize=11, fontweight='bold')
ax2.set_title('SIDE VIEW (XZ Plane): Sensor Tilt = 16.3 deg from Vertical',
              fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.legend(loc='upper right', fontsize=10)

# ===== SUBPLOT 3: TOP VIEW (XY plane) =====
ax3 = fig.add_subplot(2, 2, 3)

# Draw belt (top view - rectangle)
belt_x = [-belt_length/2, belt_length/2, belt_length/2, -belt_length/2, -belt_length/2]
belt_y = [-belt_width/2, -belt_width/2, belt_width/2, belt_width/2, -belt_width/2]
ax3.fill(belt_x, belt_y, color='gray', alpha=0.5)
ax3.plot(belt_x, belt_y, 'k-', linewidth=2, label='Belt')

# Draw sensor (top view - point with circle)
ax3.plot(sensor_x, sensor_y, 'ro', markersize=20, label='Sensor', zorder=5)

# Draw X-axis (horizontal, belt direction)
ax3.arrow(sensor_x, sensor_y, 0.6, 0,
          head_width=0.12, head_length=0.1, fc='red', ec='red', linewidth=2.5)
ax3.text(sensor_x + 0.7, sensor_y + 0.15, 'X-axis\n(96% gravity)',
         fontsize=10, fontweight='bold', color='red')

# Draw Y-axis (lateral)
ax3.arrow(sensor_x, sensor_y, 0, 0.5,
          head_width=0.12, head_length=0.1, fc='green', ec='green', linewidth=2.5)
ax3.text(sensor_x - 0.4, sensor_y + 0.6, 'Y-axis\n(28% gravity)',
         fontsize=10, fontweight='bold', color='green')

# Draw belt motion
ax3.arrow(0, -belt_width/2 - 0.5, 1.2, 0,
          head_width=0.15, head_length=0.15, fc='purple', ec='purple', linewidth=3)
ax3.text(0.5, -belt_width/2 - 0.9, 'Belt Motion Direction',
         fontsize=11, fontweight='bold', color='purple', ha='center')

# Mark the 28% gravity in Y direction
ax3.text(sensor_x + 0.15, sensor_y - 0.3, '28% gravity\nin Y direction',
         fontsize=9, style='italic', color='green',
         bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))

ax3.set_xlim([-2.5, 2.5])
ax3.set_ylim([-2.2, 1.5])
ax3.set_aspect('equal')
ax3.set_xlabel('X Direction (Belt Motion) →', fontsize=11, fontweight='bold')
ax3.set_ylabel('Y Direction (Lateral) ↑', fontsize=11, fontweight='bold')
ax3.set_title('TOP VIEW (XY Plane): Sensor Orientation from Above',
              fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3)
ax3.legend(loc='upper left', fontsize=10)

# ===== SUBPLOT 4: GRAVITY DECOMPOSITION =====
ax4 = fig.add_subplot(2, 2, 4)
ax4.axis('off')

# Title
ax4.text(0.5, 0.95, 'GRAVITY DECOMPOSITION & SENSOR FACTS',
         fontsize=13, fontweight='bold', ha='center',
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

# Info text
info_text = (
    "SENSOR ORIENTATION ANALYSIS:\n"
    "======================================\n"
    "Static Gravity Magnitude:        9.7992 m/s2\n"
    "True gravity (g):                9.8067 m/s2\n"
    "Error:                           0.076%  ✓\n"
    "Orientation drift (19 hours):    ZERO    ✓\n\n"
    "GRAVITY DECOMPOSITION:\n"
    "======================================\n"
    "X-axis:  96% of gravity (9.45 m/s2)\n"
    "         Tilted 16.3 deg from vertical\n"
    "         Pitch angle: 73.70 deg\n\n"
    "Y-axis:  28% of gravity (2.75 m/s2)\n"
    "         Roll angle: -16.29 deg\n\n"
    "Z-axis:  0.8% of gravity (0.08 m/s2)\n"
    "         Mostly perpendicular\n\n"
    "KEY CONCLUSIONS:\n"
    "======================================\n"
    "✓ Sensor is MOUNTED ON the belt\n"
    "✓ Orientation is STABLE (zero drift)\n"
    "✓ Sensor tilted ~16 deg from vertical\n"
    "✓ Calibration is EXCELLENT\n\n"
    "SOURCES OF ACCELERATION:\n"
    "======================================\n"
    "1. IMPACTS:     Bags landing (5-20 m/s2)\n"
    "2. CURVES:      Centripetal acc (2-15 m/s2)\n"
    "3. VIBRATIONS:  Belt resonance (243 Hz)\n"
    "4. ELEVATION:   Uphill/downhill (0-2 m/s2)\n"
    "5. RAMPS:       Speed changes (0.1-1 m/s2)\n"
)

ax4.text(0.05, 0.88, info_text, fontsize=9.5, family='monospace',
         verticalalignment='top', bbox=dict(boxstyle='round',
         facecolor='lightyellow', alpha=0.9, pad=1))

plt.tight_layout()
plt.savefig('sensor_visualization.png', dpi=300, bbox_inches='tight')
print("Visualization saved to: sensor_visualization.png")
plt.show()
