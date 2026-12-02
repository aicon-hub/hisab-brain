# Eval report

## eval: 1.000 on 1500 commands (different wording from training).

- en: 1.000
- ml: 1.000

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval wide: 1.000 on 2000 commands (different wording from training).

- en: 1.000
- ml: 1.000

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy: 0.993 on 2000 commands (different wording from training).

- en: 0.996
- ml: 0.990

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 0.992 |
| help | 0.984 |
| out_of_scope | 0.979 |
| query_balance | 0.989 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy2: 0.990 on 2000 commands (different wording from training).

- en: 0.991
- ml: 0.989

| label | accuracy |
|---|---|
| add_expense | 0.996 |
| add_income | 1.000 |
| delete_filter | 0.992 |
| help | 0.967 |
| out_of_scope | 0.977 |
| query_balance | 0.992 |
| query_spend | 0.996 |
| set_setting | 1.000 |

## eval noisy3: 0.993 on 2000 commands (different wording from training).

- en: 0.996
- ml: 0.989

| label | accuracy |
|---|---|
| add_expense | 0.993 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 0.979 |
| out_of_scope | 0.974 |
| query_balance | 1.000 |
| query_spend | 0.996 |
| set_setting | 1.000 |

## eval noisy8: 0.993 on 2000 commands (different wording from training).

- en: 0.994
- ml: 0.992

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 0.957 |
| out_of_scope | 0.992 |
| query_balance | 0.996 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy43: 0.994 on 2000 commands (different wording from training).

- en: 0.995
- ml: 0.992

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 0.996 |
| delete_filter | 0.996 |
| help | 0.988 |
| out_of_scope | 0.979 |
| query_balance | 0.996 |
| query_spend | 0.992 |
| set_setting | 1.000 |

## eval mg: 1.000 on 1200 commands (different wording from training).

- mg: 1.000

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy: 0.998 on 1200 commands (different wording from training).

- mg: 0.998

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 0.993 |
| out_of_scope | 1.000 |
| query_balance | 0.987 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy2: 1.000 on 1200 commands (different wording from training).

- mg: 1.000

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy3: 1.000 on 1200 commands (different wording from training).

- mg: 1.000

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy4: 0.998 on 1200 commands (different wording from training).

- mg: 0.998

| label | accuracy |
|---|---|
| add_expense | 0.993 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 0.987 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy43: 0.999 on 1200 commands (different wording from training).

- mg: 0.999

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 1.000 |
| out_of_scope | 1.000 |
| query_balance | 0.994 |
| query_spend | 1.000 |
| set_setting | 1.000 |


# Slot extraction

## eval: slot accuracy on 931 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval wide: slot accuracy on 1237 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval noisy: slot accuracy on 1237 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.828 |
| category | 0.951 |
| setting | 0.979 |
| value | 0.979 |

## eval noisy2: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.916 |
| category | 0.959 |
| setting | 0.988 |
| value | 0.988 |

## eval noisy3: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.918 |
| category | 0.959 |
| setting | 0.972 |
| value | 0.972 |

## eval noisy8: slot accuracy on 1237 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.857 |
| category | 0.952 |
| setting | 0.967 |
| value | 0.967 |

## eval noisy43: slot accuracy on 1237 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.840 |
| category | 0.964 |
| setting | 0.983 |
| value | 0.983 |

## eval mg: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.835 |
| category | 0.963 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy2: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.815 |
| category | 0.970 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy3: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.741 |
| category | 0.970 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy4: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.828 |
| category | 0.961 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy43: slot accuracy on 748 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.791 |
| category | 0.954 |
| setting | 1.000 |
| value | 1.000 |

