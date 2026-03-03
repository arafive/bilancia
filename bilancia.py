import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rc('font', family='DejaVu Sans', weight='normal', size=8)

lista_possibili_cartelle_lavoro = [
    '/media/daniele/Daniele2TB/test/bilancia',
    '/run/media/daniele.carnevale/Daniele2TB/test/bilancia',
]

cartella_lavoro = [
    x for x in lista_possibili_cartelle_lavoro if os.path.exists(x)][0]
os.chdir(cartella_lavoro)
del (lista_possibili_cartelle_lavoro)

d = {
    pd.to_datetime('2025-06-10'): 66.8,
    pd.to_datetime('2025-06-11'): 71.6,
    pd.to_datetime('2025-06-12'): 72.4,
    pd.to_datetime('2025-06-13'): 72.9,
    pd.to_datetime('2025-06-14'): np.nan,
    pd.to_datetime('2025-06-15'): 74.5,
    pd.to_datetime('2025-06-16'): np.nan,
    pd.to_datetime('2025-06-17'): np.nan,
    pd.to_datetime('2025-06-18'): np.nan,
    pd.to_datetime('2025-06-19'): np.nan,
    pd.to_datetime('2025-06-20'): np.nan,
    pd.to_datetime('2025-06-21'): np.nan,
    pd.to_datetime('2025-06-22'): np.nan,
    pd.to_datetime('2025-06-23'): np.nan,
    pd.to_datetime('2025-06-24'): np.nan,
    pd.to_datetime('2025-06-25'): np.nan,
    pd.to_datetime('2025-06-26'): np.nan,
    pd.to_datetime('2025-06-27'): np.nan,
    pd.to_datetime('2025-06-28'): np.nan,
    pd.to_datetime('2025-06-29'): np.nan,
    pd.to_datetime('2025-06-30'): np.nan,
    pd.to_datetime('2025-07-01'): np.nan,
}

df = pd.DataFrame.from_dict(d, orient='index', columns=['Peso'])

df.plot(legend=False, style='.-', lw=0.7, markersize=4)
plt.grid(axis='x', which='minor', alpha=0.3)
plt.ylim(60, 75)
plt.ylabel('kg')

plt.savefig(f'{cartella_lavoro}/plot.png', dpi=300,
            format='png', bbox_inches='tight')

# plt.show()
plt.close()

print('\n\nDone.')

