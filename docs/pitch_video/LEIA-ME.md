# Gravação do pitch de Eduardo e Nícolas

O arquivo `video_base_sem_narracao.mp4` tem **6min10s, 1080p e 24 fps**. Ele mostra os oito slides e indica quem fala em cada trecho. Não contém vozes ou imagens dos integrantes e não substitui a gravação final.

Os arquivos `../pitch_slides.pptx` e `../pitch_slides.pdf` têm os mesmos slides; o PowerPoint inclui as falas nas notas. O roteiro completo está em `../roteiro_pitch.md` e `../roteiro_pitch.pdf`.

| Tempo | Slide | Participante |
|---|---|---|
| 00:00–00:35 | Gancho e público | Eduardo |
| 00:35–01:00 | Fontes e conferências | Nícolas |
| 01:00–01:55 | Média e mediana | Eduardo |
| 01:55–02:45 | Comparação entre edições | Nícolas |
| 02:45–03:40 | Modalidade | Eduardo |
| 03:40–04:30 | Contexto entre países | Nícolas |
| 04:30–05:30 | Recomendações | Eduardo |
| 05:30–06:10 | Limitações e fechamento | Nícolas |

## Como gravar

1. Abram o PowerPoint, usem **Gravar apresentação** e ativem câmera e microfone. Gravem suas falas nos slides atribuídos. Os dois devem aparecer ao menos uma vez.
2. Usem as notas como apoio e contem a história com suas palavras. A divisão tem 205 segundos para Eduardo e 165 para Nícolas. É uma estimativa; ensaiem com cronômetro.
3. Exportem o conjunto em MP4 a 1080p. Outra opção é compartilhar o vídeo-base em uma chamada e gravar a apresentação com as câmeras dos dois; confiram as regras de gravação da ferramenta usada.
4. Assistam ao arquivo completo. A duração real deve estar entre **5 e 7 minutos**, com áudio inteligível e gráficos legíveis. Movam a câmera para não esconder os dados.
5. Publiquem no YouTube como **não listado**, ou no Google Drive com **qualquer pessoa com o link**.
6. Abram o link em janela anônima sem login. Copiem esse mesmo link para o README e o campo de texto da tarefa.

Depois da gravação e do teste, o script abaixo verifica duração e áudio do arquivo real, registra as confirmações manuais de participação/acesso e atualiza README e texto do AVA:

```powershell
.\.venv\Scripts\python.exe scripts/registrar_video.py --url "LINK_REAL_DO_YOUTUBE_OU_DRIVE" --arquivo "CAMINHO_DO_VIDEO_REAL.mp4" --eduardo-fala-e-aparece --nicolas-fala-e-aparece --acesso-anonimo-verificado
.\.venv\Scripts\python.exe scripts/verificar_entrega_final.py --exigir-entrega-completa
```

O reconhecimento dos participantes e o teste anônimo são conferências humanas; o script registra a declaração de quem usa os argumentos. Ele não identifica pessoas automaticamente. O vídeo-base é recusado como vídeo real.

Publiquem as alterações resultantes no GitHub. A contribuição real de Nícolas também precisa estar registrada para a conferência completa passar.
