# 1- BASE DE CONHECIMENTO

REGRAS = [
    {"id": "R01", "sintomas": ["nao_liga", "sem_luz_placa"], "diagnostico": "Fonte de alimentacao queimada ou cabo de energia desligado."},
    {"id": "R02", "sintomas": ["nao_liga", "luz_placa_acesa", "bipa_continuo"], "diagnostico": "Curto-circuito na placa-mae ou problema grave de energia."},
    {"id": "R03", "sintomas": ["liga_e_desliga_imediato", "cooler_parado"], "diagnostico": "Superaquecimento instantaneo ou falha no cooler do processador."},
    {"id": "R04", "sintomas": ["liga", "cheiro_de_queimado"], "diagnostico": "Componente em curto. Desligue imediatamente!"},
    {"id": "R05", "sintomas": ["liga", "nao_salva_data"], "diagnostico": "Bateria da placa-mae descarregada."},
    {"id": "R06", "sintomas": ["liga", "sem_video", "bipes_curtos"], "diagnostico": "Memoria RAM com mau contato ou defeituosa."},
    {"id": "R07", "sintomas": ["liga", "sem_video", "bipe_longo"], "diagnostico": "Placa de video dedicada mal encaixada ou com defeito."},
    {"id": "R08", "sintomas": ["liga", "tela_azul", "reinicia_sozinho"], "diagnostico": "Memoria RAM com instabilidade ou driver corrompido."},
    {"id": "R09", "sintomas": ["liga", "video_triscado_ou_artefatos"], "diagnostico": "Problema no chip grafico (GPU) ou cabo danificado."},
    {"id": "R10", "sintomas": ["liga", "imagem_muito_escura"], "diagnostico": "Inversor da tela queimado ou problema no backlight."},
    {"id": "R11", "sintomas": ["liga", "mensagem_no_bootable_device"], "diagnostico": "HD/SSD nao reconhecido. Verifique os cabos."},
    {"id": "R12", "sintomas": ["liga", "windows_muito_lento", "barulho_estranho"], "diagnostico": "HD mecanico com setores defeituosos."},
    {"id": "R13", "sintomas": ["liga", "trava_na_logo_do_windows"], "diagnostico": "Sistema operacional corrompido."},
    {"id": "R14", "sintomas": ["liga", "nao_reconhece_ssd_novo"], "diagnostico": "SSD incompativel ou porta M.2 desativada."},
    {"id": "R15", "sintomas": ["liga", "some_o_hd_aleatoriamente"], "diagnostico": "Mal contato no cabo SATA ou porta ruim."},
    {"id": "R16", "sintomas": ["liga", "sem_internet_cabo", "luz_porta_apagada"], "diagnostico": "Cabo de rede danificado ou placa queimada."},
    {"id": "R17", "sintomas": ["liga", "usb_nao_funciona"], "diagnostico": "Portas USB em curto ou falta de drivers."},
    {"id": "R18", "sintomas": ["liga", "audio_nao_sai_som"], "diagnostico": "Driver de audio desinstalado ou conector quebrado."},
    {"id": "R19", "sintomas": ["liga", "teclado_nao_responde"], "diagnostico": "Teclado travado ou problema de driver."},
    {"id": "R20", "sintomas": ["liga", "mouse_nao_move_cursor"], "diagnostico": "Sensor sujo, pilha fraca ou porta USB ruim."},
    {"id": "R21", "sintomas": ["liga", "nao_conecta_wi_fi"], "diagnostico": "Placa Wi-Fi desligada, sem driver ou antena solta."}
]

# 2- MOTOR DE INFERÊNCIA (Encadeamento para Frente)

    def rodar_motor_inferencia(sintomas_usuario, rastro_explicacao):
    diagnosticos_encontrados = []

    for regra in REGRAS:
        rastro_explicacao.append(f"Verificando regra {regra['id']}...")

        match = True
        for sintoma_regra in regra["sintomas"]:
            if sintoma_regra not in sintomas_usuario:
                match = False
                break

        if match:
            rastro_explicacao.append(f"-> Sucesso! A regra {regra['id']} foi acionada.")
            diagnosticos_encontrados.append((regra["id"], regra["diagnostico"]))

    return diagnosticos_encontrados