# Measure I stage 2: workflow runs

Script frozen at sha256 prefix in addendum section 17. Each run's args are
`{"label":<label>,"model":<tier>,"effort":"low","compact":true,"cells":[<cell>]}`.

Part A cell: `{"family":"TS","size":"P4","seed":7407,"n":52,"skip":12*(k-1),"take":12,"forms":["ts_pool"]}`

| Label | Task | Run |
|---|---|---|
| i2a-haiku-1 | wwp4v86sf | wf_faeeb08a-fdd |
| i2a-haiku-2 | w2rnzsmh4 | wf_51a7fac0-7b4 |
| i2a-haiku-3 | wy3m4qpss | wf_aed93369-c50 |
| i2a-haiku-4 | wznzlke2v | wf_6dafbbb4-dd3 |
| i2a-sonnet-1 | wpkan9q7g | wf_235f9fae-048 |
| i2a-sonnet-2 | wa2m6x4cg | wf_cbe98f74-4b1 |
| i2a-sonnet-3 | w271ul09d | wf_44084f03-c6c |
| i2a-sonnet-4 | ws87ny0sq | wf_59504295-8d4 |

Part B cell: `{"family":"TS","size":"std","seed":7307,"n":18,"skip":8*(k-1),"take":8,"forms":["ts_team"],"conds":["CLEAN+B+TW","CLEAN+B+TA"]}`
Part C cell: `{"family":"TS","size":"std","seed":7307,"n":18,"skip":8*(k-1),"take":8,"forms":["ts_claim"],"conds":["CLEAN"]}`

| Label | Task | Run |
|---|---|---|
| i2b-haiku-1 | w5poqw42g | wf_2d5999e0-520 |
| i2b-haiku-2 | wsovne4nt | wf_0a6b9ef8-833 |
| i2b-sonnet-1 | woy11v21t | wf_300b5a1d-a3f |
| i2b-sonnet-2 | w6elp62oc | wf_ffa54412-ef4 |
| i2c-haiku-1 | wei3v2ybq | wf_c447a280-c8d |
| i2c-haiku-2 | wgf2qivbw | wf_5db0c03c-8fb |
| i2c-sonnet-1 | wv2dv0ze8 | wf_edc169f6-4db |
| i2c-sonnet-2 | wknlfyyoy | wf_160765d0-38c |
