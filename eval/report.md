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
| amount_paise | 0.891 |
| category | 0.866 |
| setting | 0.709 |
| value | 0.709 |

## eval noisy2: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.896 |
| category | 0.896 |
| setting | 0.729 |
| value | 0.729 |

## eval noisy3: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.893 |
| category | 0.894 |
| setting | 0.749 |
| value | 0.749 |

## eval noisy8: slot accuracy on 1251 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.906 |
| category | 0.902 |
| setting | 0.721 |
| value | 0.721 |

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
| amount_paise | 0.857 |
| category | 0.895 |
| setting | 0.606 |
| value | 0.606 |

## eval mgnoisy2: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.867 |
| category | 0.913 |
| setting | 0.655 |
| value | 0.655 |

## eval mgnoisy3: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.915 |
| category | 0.933 |
| setting | 0.642 |
| value | 0.642 |

## eval mgnoisy4: slot accuracy on 762 commands with slots

| slot | accuracy |
|---|---|
| amount_paise | 0.932 |
| category | 0.924 |
| setting | 0.667 |
| value | 0.667 |

