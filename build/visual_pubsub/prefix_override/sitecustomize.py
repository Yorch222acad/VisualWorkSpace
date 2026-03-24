import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/yorch/Documentos/archivos_de_programas/robotica/ws_visual/install/visual_pubsub'
