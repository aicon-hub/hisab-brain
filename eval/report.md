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

## eval noisy: 0.996 on 2000 commands (different wording from training).

- en: 0.998
- ml: 0.994

| label | accuracy |
|---|---|
| add_expense | 0.993 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 0.992 |
| out_of_scope | 0.992 |
| query_balance | 0.992 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy2: 0.992 on 2000 commands (different wording from training).

- en: 0.992
- ml: 0.991

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 0.992 |
| help | 0.963 |
| out_of_scope | 0.981 |
| query_balance | 0.996 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy3: 0.993 on 2000 commands (different wording from training).

- en: 0.997
- ml: 0.988

| label | accuracy |
|---|---|
| add_expense | 0.993 |
| add_income | 1.000 |
| delete_filter | 1.000 |
| help | 0.979 |
| out_of_scope | 0.970 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy8: 0.993 on 2000 commands (different wording from training).

- en: 0.998
- ml: 0.988

| label | accuracy |
|---|---|
| add_expense | 0.996 |
| add_income | 0.996 |
| delete_filter | 1.000 |
| help | 0.983 |
| out_of_scope | 0.977 |
| query_balance | 0.992 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval noisy43: 0.997 on 2000 commands (different wording from training).

- en: 0.998
- ml: 0.995

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 1.000 |
| delete_filter | 0.996 |
| help | 0.992 |
| out_of_scope | 0.985 |
| query_balance | 1.000 |
| query_spend | 1.000 |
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
| help | 0.980 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy2: 0.995 on 1200 commands (different wording from training).

- mg: 0.995

| label | accuracy |
|---|---|
| add_expense | 0.993 |
| add_income | 0.993 |
| delete_filter | 1.000 |
| help | 0.980 |
| out_of_scope | 1.000 |
| query_balance | 0.992 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy3: 0.996 on 1200 commands (different wording from training).

- mg: 0.996

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 0.967 |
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
| add_expense | 1.000 |
| add_income | 0.993 |
| delete_filter | 1.000 |
| help | 0.987 |
| out_of_scope | 1.000 |
| query_balance | 1.000 |
| query_spend | 1.000 |
| set_setting | 1.000 |

## eval mgnoisy43: 0.993 on 1200 commands (different wording from training).

- mg: 0.993

| label | accuracy |
|---|---|
| add_expense | 1.000 |
| add_income | 0.980 |
| delete_filter | 1.000 |
| help | 0.974 |
| out_of_scope | 1.000 |
| query_balance | 0.992 |
| query_spend | 1.000 |
| set_setting | 1.000 |


# Slot extraction

## eval: slot accuracy on 945 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval wide: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval noisy: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.916 |
| category | 0.937 |
| setting | 0.980 |
| value | 0.980 |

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

## eval noisy8: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.930 |
| category | 0.953 |
| setting | 0.980 |
| value | 0.980 |

## eval noisy43: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.934 |
| category | 0.946 |
| setting | 0.980 |
| value | 0.980 |


## eval mg: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 1.000 |
| category | 1.000 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.894 |
| category | 0.951 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy2: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.911 |
| category | 0.969 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy3: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.942 |
| category | 0.969 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy4: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.949 |
| category | 0.973 |
| setting | 1.000 |
| value | 1.000 |

## eval mgnoisy43: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.904 |
| category | 0.978 |
| setting | 1.000 |
| value | 1.000 |

