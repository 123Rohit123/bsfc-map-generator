import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os, io, base64

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_and_train():
    df = pd.read_csv(os.path.join(BASE_DIR, 'Automobile.csv'))
    df['horsepower'] = pd.to_numeric(df['horsepower'], errors='coerce')
    df['horsepower'] = df['horsepower'].fillna(df['horsepower'].median())

    # Engineer BSFC-related features from available columns
    df['rpm_estimate']      = 5000 / df['acceleration']
    df['torque_estimate']   = (df['horsepower'] * 5252) / df['rpm_estimate']
    df['throttle_estimate'] = df['horsepower'] / df['horsepower'].max()
    df['bsfc_proxy']        = (df['displacement'] / df['mpg']) * 10

    features = ['displacement','horsepower','weight',
                'rpm_estimate','torque_estimate','throttle_estimate','cylinders']
    X = df[features]
    y = df['bsfc_proxy']

    model = Pipeline([
        ('scaler', StandardScaler()),
        ('gb', GradientBoostingRegressor(
            n_estimators=300, learning_rate=0.05,
            max_depth=4, random_state=42))
    ])
    model.fit(X, y)
    return model, df

def generate_bsfc_map(displacement, horsepower, weight, cylinders):
    model, df = load_and_train()

    rpm_range      = np.linspace(800,  6500, 40)
    torque_range   = np.linspace(50,   400,  40)
    rpm_grid, torque_grid = np.meshgrid(rpm_range, torque_range)

    throttle_grid = (torque_grid / torque_range.max())
    accel_est     = 5000 / rpm_grid
    hp_est        = (torque_grid * rpm_grid) / 5252

    rows = pd.DataFrame({
        'displacement':     np.full(rpm_grid.size, displacement),
        'horsepower':       hp_est.ravel(),
        'weight':           np.full(rpm_grid.size, weight),
        'rpm_estimate':     rpm_grid.ravel(),
        'torque_estimate':  torque_grid.ravel(),
        'throttle_estimate':throttle_grid.ravel(),
        'cylinders':        np.full(rpm_grid.size, cylinders),
    })

    bsfc_grid = model.predict(rows).reshape(rpm_grid.shape)

    # ── Plot ──────────────────────────────────────────────────
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor('#1a1a2e')

    # Left: BSFC contour map
    ax = axes[0]
    ax.set_facecolor('#16213e')
    contour = ax.contourf(rpm_grid, torque_grid, bsfc_grid,
                          levels=20, cmap='RdYlGn_r')
    contour_lines = ax.contour(rpm_grid, torque_grid, bsfc_grid,
                               levels=10, colors='white', alpha=0.3, linewidths=0.5)
    ax.clabel(contour_lines, inline=True, fontsize=7, fmt='%.0f', colors='white')
    plt.colorbar(contour, ax=ax, label='BSFC (g/kWh) — lower is better')

    # Mark sweet spot
    min_idx   = np.unravel_index(np.argmin(bsfc_grid), bsfc_grid.shape)
    best_rpm  = rpm_grid[min_idx]
    best_torq = torque_grid[min_idx]
    best_bsfc = bsfc_grid[min_idx]
    ax.plot(best_rpm, best_torq, 'w*', markersize=15, label=f'Sweet spot')
    ax.annotate(f'BEST\n{best_rpm:.0f} RPM\n{best_torq:.0f} Nm',
                xy=(best_rpm, best_torq), xytext=(best_rpm+400, best_torq+40),
                color='white', fontsize=8,
                arrowprops=dict(arrowstyle='->', color='white'))
    ax.set_xlabel('Engine RPM', color='white')
    ax.set_ylabel('Torque (Nm)', color='white')
    ax.set_title('BSFC Map — Fuel Consumption Efficiency', color='white', fontweight='bold')
    ax.tick_params(colors='white')
    ax.legend(facecolor='#16213e', labelcolor='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')

    # Right: RPM vs BSFC line at optimal torque
    ax2 = axes[1]
    ax2.set_facecolor('#16213e')
    bsfc_at_best_torque = bsfc_grid[min_idx[0], :]
    ax2.plot(rpm_range, bsfc_at_best_torque, color='#00d4ff', linewidth=2.5)
    ax2.axvline(best_rpm, color='#ffd700', linestyle='--',
                linewidth=1.5, label=f'Sweet spot: {best_rpm:.0f} RPM')
    ax2.fill_between(rpm_range, bsfc_at_best_torque,
                     alpha=0.2, color='#00d4ff')
    ax2.set_xlabel('Engine RPM', color='white')
    ax2.set_ylabel('BSFC (g/kWh)', color='white')
    ax2.set_title('BSFC vs RPM at Optimal Torque', color='white', fontweight='bold')
    ax2.tick_params(colors='white')
    ax2.legend(facecolor='#16213e', labelcolor='white')
    ax2.set_facecolor('#16213e')
    for spine in ax2.spines.values():
        spine.set_edgecolor('#444')

    plt.tight_layout()

    # Convert to base64 for HTML
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=130,
                facecolor='#1a1a2e', bbox_inches='tight')
    buf.seek(0)
    img_b64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()

    # Recommendations
    recommendations = []
    if best_bsfc < 280:
        recommendations.append("Excellent efficiency — engine is well optimised")
    elif best_bsfc < 320:
        recommendations.append("Good efficiency — minor tuning can improve further")
    else:
        recommendations.append("Poor efficiency — consider reducing displacement or weight")

    if best_rpm < 2000:
        recommendations.append("Sweet spot at low RPM — good for city/hybrid use")
    elif best_rpm < 3500:
        recommendations.append("Sweet spot at mid RPM — balanced road performance")
    else:
        recommendations.append("Sweet spot at high RPM — suited for highway/performance")

    if cylinders <= 4:
        recommendations.append("4-cylinder or less — naturally efficient, low friction losses")
    elif cylinders == 6:
        recommendations.append("6-cylinder — balance of power and efficiency")
    else:
        recommendations.append("8-cylinder — high power but watch fuel costs at low loads")

    return {
        'chart':            img_b64,
        'best_rpm':         round(best_rpm),
        'best_torque':      round(best_torq),
        'best_bsfc':        round(best_bsfc, 1),
        'recommendations':  recommendations,
    }