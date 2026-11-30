"""Wave 45 (t1): fn_8041BE30 (channel r20 and entry r21 in retail, the other way round here; no
declaration order moves them): the channel step and the entry's type."""
ALTS = {
    "step": ("    channel->m_next = (MotionCallback *)entry;\n    channel = channel->m_next;\n",
             ["    channel->m_next = (MotionCallback *)entry;\n    channel = (MotionCallback *)entry;\n",
              "    channel = channel->m_next = (MotionCallback *)entry;\n"]),
    "first": ("    channel = model->m_callbacks;\n", ["    channel = (MotionCallback *)(model + 1);\n"]),
    "cb": ("    model->m_callbacks = (MotionCallback *)(model + 1);\n", ["    channel = (MotionCallback *)(model + 1);\n    model->m_callbacks = channel;\n"]),
}
ALTS_MODE = "cross"
