import matplotlib.pyplot as plt
import numpy as np

venues = ['ICRA', 'IROS', 'RA-L', 'T-RO', 'T-Mech', 'T-ASE']
counts = [32, 36, 33, 3, 7, 17]
total = sum(counts)

colors = ['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B2', '#937860']

fig, ax = plt.subplots(figsize=(8, 7))

wedges, _ = ax.pie(
    counts,
    colors=colors,
    startangle=90,
    wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2),
)

for i, (wedge, venue, count) in enumerate(zip(wedges, venues, counts)):
    angle = (wedge.theta1 + wedge.theta2) / 2
    pct = count / total * 100

    # 조각 내부: %와 개수
    xi = 0.72 * np.cos(np.radians(angle))
    yi = 0.72 * np.sin(np.radians(angle))
    ax.annotate(
        f'{pct:.1f}%\n({count})',
        xy=(xi, yi),
        ha='center', va='center',
        fontsize=9.5, fontweight='bold', color='white'
    )

    # 조각 외부: venue명 (인출선 포함)
    xo = 1.15 * np.cos(np.radians(angle))
    yo = 1.15 * np.sin(np.radians(angle))
    xt = 1.3 * np.cos(np.radians(angle))
    yt = 1.3 * np.sin(np.radians(angle))
    ha = 'left' if np.cos(np.radians(angle)) >= 0 else 'right'
    ax.annotate(
        venue,
        xy=(xo, yo),
        xytext=(xt, yt),
        ha=ha, va='center',
        fontsize=10, fontweight='bold', color=colors[i],
        arrowprops=dict(arrowstyle='-', color=colors[i], lw=1.2),
    )

# 도넛 중앙: 총합
ax.text(0, 0, f'Total\n{total}', ha='center', va='center',
        fontsize=20, fontweight='bold', color='#333333')

ax.set_title('Publication Venues Distribution(2012-2026), \nfilterd by "surg" and "auto"', fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('venue_donut.png', dpi=150, bbox_inches='tight')
plt.show()
print(f"Saved: venue_donut.png  (total={total})")
