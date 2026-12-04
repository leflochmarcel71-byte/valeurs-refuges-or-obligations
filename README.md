# Or vs obligations vs actions : les valeurs refuges ont-elles protégé ?

En théorie, quand les actions baissent, l'or et les obligations d'État longues protègent le portefeuille. Ce projet vérifie si c'était le cas entre fin 2021 et fin 2026, une période marquée par la plus forte remontée des taux depuis des décennies.

![Graphique](chart.png)

## Univers comparé

| Ticker | Quoi |
|---|---|
| GLD | SPDR Gold Shares : l'or physique |
| TLT | iShares 20+ Year Treasury Bond ETF : obligations d'État américaines à plus de 20 ans |
| SPY | S&P 500 : les actions |

## Résultats (déc. 2021 → déc. 2026, clôtures mensuelles)

| Ticker | Groupe | Perf. totale | Perf. annualisée | Volatilité ann. | Rendement/risque | Pire baisse |
|:--|:--|:--|:--|:--|--:|:--|
| GLD | Or | +100.5% | +14.9% | 17.9% | 0.83 | -31.3% |
| SPY | Actions | +55.6% | +9.2% | 15.6% | 0.59 | -24.8% |
| TLT | Obligations | -46.1% | -11.6% | 14.7% | -0.79 | -47.5% |

Corrélations mensuelles : or / actions **0,19**, obligations / actions **0,54**.

## Ce que j'en retiens

1. **L'or a doublé et bat les actions**, avec le meilleur rapport rendement/risque des trois.
2. **En 2022, l'or a vraiment joué son rôle de refuge** : −1 % sur l'année, quand les actions perdaient 19 % et les obligations longues 33 %.
3. **Les obligations longues ont été un piège.** −46 % en 5 ans (hors coupons) : quand les taux montent, le prix des obligations à long terme chute fortement.
4. **Les obligations n'ont pas diversifié** : elles ont évolué dans le même sens que les actions (corrélation de 0,54). Le portefeuille classique 60/40 a donc perdu sa protection.
5. **L'or n'est pas sans risque pour autant** : −29 % depuis son sommet de février 2026.

## Lancer l'analyse

```bash
pip install -r requirements.txt
python benchmark.py        # tableau, corrélations, régénère chart.png
python benchmark.py --md   # tableau au format Markdown
```

## Méthode et limites

- Données : clôtures mensuelles Interactive Brokers (`data/prices_monthly.csv`).
- **Les coupons ne sont pas inclus, et pour TLT ça compte beaucoup** : environ 3 à 4 % par an, donc la perte réelle est nettement moins forte que −46 %. Les dividendes du S&P 500 manquent aussi.
- Le ratio « rendement/risque » vaut perf. annualisée / volatilité, sans taux sans risque. Une seule période, exceptionnelle pour les taux : **ce n'est pas un conseil d'investissement.**
