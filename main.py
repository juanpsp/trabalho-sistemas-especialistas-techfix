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

# 3. INTERFACE COM O USUÁRIO E TRATAMENTO DE EXCEÇÕES
def obter_sintomas_usuario():
    sintomas = []
    print("\n--- PASSO A PASSO DA TRIAGEM ---")
    print("Responda com [s] para Sim ou [n] para Nao:\n")

    perguntas = [
        ("O computador nao da nenhum sinal de vida?", "nao_liga"),
        ("A placa-mae esta totalmente apagada (sem luzes)?", "sem_luz_placa"),
        ("A luz da placa-mae acende?", "luz_placa_acesa"),
        ("Escuta bipes continuos ao tentar ligar?", "bipa_continuo"),
        ("O computador liga e desliga sozinho imediatamente?",
"liga_e_desliga_imediato"),
        ("O cooler do processador esta parado?", "cooler_parado"),
        ("O computador chega a ligar (acende luzes ou gira coolers)?", "liga"),
        ("Voce sente cheiro de queimado vindo da maquina?", "cheiro_de_queimado"),
        ("A data e a hora do sistema desconfiguram sempre que desliga?",
"nao_salva_data"),
        ("A tela fica totalmente preta (sem video)?", "sem_video"),
        ("Escuta bipes curtos repetidos ao ligar?", "bipes_curtos"),
        ("Escuta um bipe longo ao ligar?", "bipe_longo"),
        ("O computador apresenta tela azul?", "tela_azul"),
        ("O computador reinicia sozinho aleatoriamente?", "reinicia_sozinho"),
        ("A imagem aparece riscada ou com falhas graficas (artefatos)?",
"video_triscado_ou_artefatos"),
        ("A tela fica extremamente escura (quase impossivel de enxergar)?",
"imagem_muito_escura"),
        ("Aparece a mensagem 'No Bootable Device' na tela?",
"mensagem_no_bootable_device"),
        ("O Windows esta extremamente lento?", "windows_muito_lento"),
        ("Escuta barulhos estranhos (estalos/tec-tec) vindos do HD?",
"barulho_estranho"),
        ("O sistema trava na tela da logo do Windows?",
"trava_na_logo_do_windows"),
        ("Instalou um SSD novo e ele nao e reconhecido?",
"nao_reconhece_ssd_novo"),
        ("O HD some do sistema aleatoriamente durante o uso?",
"some_o_hd_aleatoriamente"),
        ("Esta sem internet usando o cabo de rede?", "sem_internet_cabo"),
        ("A luz da porta de rede (onde conecta o cabo) esta apagada?",
"luz_porta_apagada"),
        ("As portas USB pararam de funcionar?", "usb_nao_funciona"),
        ("O computador nao sai som nenhum?", "audio_nao_sai_som"),
        ("O teclado nao responde ao digitar?", "teclado_nao_responde"),
        ("O cursor do mouse nao se move na tela?", "mouse_nao_move_cursor"),
        ("O computador nao conecta na rede Wi-Fi?", "nao_conecta_wi_fi")
    ]

    for texto_pergunta, codigo_sintoma in perguntas:
        while True:
            try:
                resposta = input(f"{texto_pergunta} (s/n): ").strip().lower()
                if resposta in ['s', 'sim']:
                    sintomas.append(codigo_sintoma)
                    break
                elif resposta in ['n', 'nao', 'não']:
                    break
                else:
                    print("Entrada invalida! Digite apenas 's' para sim ou 'n' para nao.")
            except Exception as e:
                print(f"Erro na leitura: {e}. Tente novamente.")
    return sintomas


# Parte 4 - Fluxo principal e explicacao do diagnostico
def main():
    print("=" * 42)
    print(" TechFix - Assistencia Tecnica")
    print("=" * 42)
    historico_regras = []
    lista_sintomas = obter_sintomas_usuario()
    print("\nProcessando os sintomas informados...")
    diagnosticos = rodar_motor_inferencia(lista_sintomas, historico_regras)
    print("\n" + "-" * 42)
    print("RESULTADO DO DIAGNOSTICO")
    print("-" * 42)
    if len(diagnosticos) > 0:
        print("Possivel(is) problema(s) identificado(s):")
        for item in diagnosticos:
            print(" -> [" + item[0] + "] " + item[1])
    else:
        print("Nao foi possivel chegar a um diagnostico com esses dados.")
        print("Orientacao: encaminhar o equipamento para analise presencial.")

    print("\n--- Rastro da decisao (Explicacao) ---")
    print("Quantidade de regras avaliadas:", len(REGRAS))
    for etapa in historico_regras:
        print(" *", etapa)

if __name__ == "__main__":
    main()