# Textos em PT das builds de Path of Exile 1 (3.30 Covens of Umbra). Fonte: guias do Maxroll.
B = {}
def b(id, **k): B[id] = k

b('p1-boneshatter-juggernaut', slug='boneshatter-juggernaut-league-starter', tp='Boneshatter · Destruidor', t='Boneshatter Juggernaut', dif='Fácil',
 d='Muito resistente e barata, boa até para Hardcore. Guia de Zizaran (Maxroll).',
 resumo='Uma das builds de início de liga mais resistentes do jogo. Usa a gema transfigurada Boneshatter of Complex Trauma para aplicar sangramento (Bleed) forte. O Juggernaut dá imunidade a lentidão, Endurance Charges sempre ativas e muita regeneração de vida. Não precisa de nenhum item único para funcionar e vai da campanha até os chefes do endgame.',
 fortes=['Muito resistente', 'Mata os chefes Uber', 'Barata', 'Chega rápido nas 4 Watchstones'],
 atencao=['Velocidade de limpeza mediana', 'Escala menos no fim', 'Precisa da gema transfigurada', 'Ryslatha\'s Coil pode ser difícil de achar'],
 jogar=['Level 1 a 4: Ground Slam. Chegue perto dos monstros e bata no chão (dá mais dano de perto).', 'Level 4 a 12: Spectral Throw (mais rápido) ou continue no Ground Slam se preferir.', 'Level 12 até o fim da campanha: Sunder, uma pancada no chão com muito alcance.', 'Use Intimidating Cry nos chefes: dobra o dano dos próximos dois ataques.', 'Nos mapas: Boneshatter of Complex Trauma acumula Trauma (mais dano a cada golpe). Mantenha os acúmulos.', 'Use Vaal Molten Shell e Cast when Damage Taken para uma camada extra de defesa.'],
 asc=[['Unstoppable','Ignora lentidão e stun, e dá 10% de velocidade de movimento.'],['Unflinching','Junto com o auto-dano do Boneshatter, mantém as Endurance Charges sempre ativas e dá +1 carga máxima.'],['Untiring','Regenera mais vida do que o Boneshatter tira de você.'],['Unrelenting','Mais resistência com as Endurance Charges ativas.']],
 uni=[['Kaom\'s Sign','Anel comum que ajuda muito a build.'],['Ryslatha\'s Coil','Cinto com cerca de 40% mais dano: prioridade número 1 de único.']],
 dicas=['Na campanha, coloque vida e resistências em todo item que não seja arma, mas priorize os links das gemas.', 'Use dois Iron Rings e um Rustic Sash assim que puder: aumentam o dano mesmo comuns.', 'Mantenha a Blood Sap Tincture: equivale a mais uma gema de suporte (~30% mais dano).'])

b('p1-ice-crash-chieftain', slug='ice-crash-ignite-chieftain-league-starter', tp='Ice Crash Ignite · Chefe Guerreiro', t='Ice Crash Ignite Chieftain', dif='Médio',
 d='Pancadas de gelo que incendeiam e explodem em cadeia. Guia de Crouching_Tuna (Maxroll).',
 resumo='O Chieftain usa Warcries para fortalecer o Ice Crash (pancada de gelo), que incendeia os inimigos (Ignite) graças ao cinto Dyadian Dawn. Com Hinekora, Death\'s Fury, os inimigos podem explodir ao morrer e espalhar o Ignite numa reação em cadeia. Vai da campanha até os chefes finais.',
 fortes=['Ótima limpeza de mapas', 'Escala bem', 'Fácil de equipar', 'Ignite se espalha sozinho', 'Resistente'],
 atencao=['Precisa do cinto único Dyadian Dawn para trocar', 'Velocidade de ataque baixa', 'Exige respec', 'Act 1 chato'],
 jogar=['Suba com Sunder e escolha a ascendência Berserker até conseguir o Dyadian Dawn (ou Story of the Vaal, se o cinto estiver caro).', 'No Act 1, coloque Shield Charge na arma secundária (troca com X) para mais mobilidade.', 'Deixe um Ice Crash subindo de level na arma secundária.', 'Use Intimidating Cry em monstros raros e chefes: muito dano nos próximos ataques.', 'Com o cinto, faça o respec para Chieftain e Ice Crash Ignite.'],
 asc=[['Hinekora, Death\'s Fury','Inimigos podem explodir e espalhar o Ignite.'],['Tukohama, War\'s Herald','Mais dano e defesa enquanto você fica parado batendo.'],['Tasalio, Cleansing Water','Defesa e recuperação.'],['Valako, Storm\'s Embrace','Defesa extra.']],
 uni=[['Dyadian Dawn','Cinto que deixa todo dano incendiar. Obrigatório para o Ice Crash Ignite (raridade T3).']],
 dicas=['Pegue Resolute Technique na árvore para resolver a precisão (Accuracy).', 'Resistências são muito importantes: confira na ficha do personagem (C, aba Defesa) sempre que trocar itens.', 'Em SSF você pode ficar no Sunder por um bom tempo até o cinto cair.'])

b('p1-earthquake-gladiator', slug='earthquake-gladiator-league-starter', tp='Earthquake · Gladiador', t='Earthquake Gladiator', dif='Fácil',
 d='Explosões de sangramento com escudo: resistente e barata. Guia de Zizaran (Maxroll).',
 resumo='Build muito resistente que mata qualquer chefe e limpa mapas com uma das mecânicas mais divertidas do jogo: explosões de sangramento. Nos mapas você só usa Shield Charge e ataca os monstros para eles explodirem. Contra chefes, aplica um sangramento forte e desvia quando precisa. Custa pouco para começar e é uma das melhores para Hardcore.',
 fortes=['Muito resistente', 'Mata qualquer chefe', 'Barata', 'Ótima para Hardcore e SSF'],
 atencao=['Precisa trocar de machado de duas mãos para uma mão + escudo depois do Merciless Lab'],
 jogar=['No leveling, use machados de duas mãos. Depois do Merciless Lab, troque para machado de uma mão + escudo e faça respec dos nós de duas mãos.', 'Fique na Blood Stance (Blood and Sand): o bônus de dano é grande.', 'Leap Slam seguido de Frostblink corta a animação de pouso e acelera muito.', 'Use War Banner quando precisar de dano: cheio, dá 24% mais dano.', 'Nos mapas: Shield Charge até o grupo, Earthquake, e siga em frente enquanto eles explodem.'],
 asc=[['Gratuitous Violence','Faz os grupos explodirem. Exploda monstros normais em cima de um raro para matá-lo rápido.'],['Jagged Technique','Você não precisa de chance de Aggravate.'],['Determined Survivor','Funciona como se o escudo tivesse 50% de bloqueio.'],['More Than Skill','Fica ativo quase sempre que você precisa.']],
 uni=[],
 dicas=['Use um Sapphire Ring para o chefe Merveil.', 'Troque o Brine King pelo Lunaris no Pantheon quando tiver imunidade a ailments.', 'Crafting bench: crie resistências extras por 1 Orb of Transmutation, até em itens comuns.'])

b('p1-cyclone-slayer', slug='cyclone-shockwave-slayer-league-starter', tp='Cyclone Shockwave · Executor', t='Cyclone Shockwave Slayer', dif='Fácil',
 d='Gira sem parar com ondas de choque e clones que também giram. Guia de Cptn Garbage (Maxroll).',
 resumo='Você gira com Cyclone, sempre em movimento, atravessando hordas de monstros. A Shockwave Support cria pulsos de dano em área a cada acerto, e o General\'s Cry invoca cópias suas que também giram até os alvos. Não precisa de item único para funcionar, mas melhora com The Magnate, Death Rush, Rumi\'s Concoction e Abyssus.',
 fortes=['Muito móvel', 'Limpa a tela', 'Não precisa de itens únicos', 'Recuperação de vida absurda (Slayer)'],
 atencao=['A variante sem Cyclone of Tumult troca dano por velocidade'],
 jogar=['Level 1 a 12: Spectral Throw. Posicione-se para o ponto de retorno ficar dentro do monstro: acerta até 4 vezes.', 'Level 12 a 28: Sunder.', 'Level 28 em diante: Cyclone com Shockwave.', 'Use Frostblink e Leap Slam para se mover.', 'Reserve Precision (precisão), Blood and Sand (fique na Blood Stance) e Herald of Ash.', 'Use Decoy Totem ou Steelskin contra monstros fortes.'],
 asc=[['Impact','Precisão, alcance, área por abate e 15% mais dano.'],['Bane of Legends','Bônus de dano e imunidade a dano refletido.'],['Brutal Fervour','O Leech de vida continua por até 20 s, mesmo com vida cheia, e 10% menos dano recebido.'],['Headsman','Mata na hora quem cai abaixo de 20% de vida (cerca de 25% mais DPS).']],
 uni=[['The Magnate','Cinto útil.'],['Death Rush','Anel com velocidade e Onslaught.'],['Rumi\'s Concoction','Frasco de bloqueio.'],['Abyssus','Elmo de muito dano, para quem se arrisca.']],
 dicas=['Para usar o Cyclone of Tumult (mais dano, menos velocidade), equipe The Stampede e troque a Death Rush por um anel raro.'])

b('p1-lightning-arrow-deadeye', slug='lightning-arrow-deadeye-league-starter', tp='Lightning Arrow · Atiradora', t='Lightning Arrow Deadeye', dif='Fácil',
 d='Arco elétrico que atravessa e volta por todos os inimigos. Guia de Crouching_Tuna (Maxroll).',
 resumo='Build de arco à distância que acumula dano elemental fixo para ter muito dano enquanto corre pela campanha e pelos mapas. É uma máquina de farmar mapas com orçamento médio: dispara incontáveis projéteis que atravessam (Pierce) e voltam (Return) por todos os inimigos.',
 fortes=['Mapeia muito rápido', 'Fácil de subir de level', 'Fácil de equipar', 'Funciona em SSF', 'Joga à distância'],
 atencao=['Fraca contra chefes', 'Não serve para Hardcore', 'O topo da build é caro'],
 jogar=['No começo, até ter um bom arco, use Elemental Hit of the Spectrum no lugar do Lightning Arrow: dá muito dano fixo.', 'Depois troque para Lightning Arrow: as duas escalam quase igual.', 'Trinity Support dá muito dano quando dois elementos acertam com força.', 'Use Artillery Ballista e Mirage Archer para dano extra.', 'Gaste os Chaos Orbs da campanha em equipamentos quando os mapas ficarem difíceis.'],
 asc=[['Gathering Winds','No Normal Lab: buff Tailwind (velocidade de ação).'],['Far Shot','No Cruel Lab: projéteis causam até 30% mais dano quanto mais longe viajam.'],['Endless Munitions','No Merciless Lab: +2 projéteis.'],['Focal Point','Por último: deixa o Sniper\'s Mark muito mais forte.']],
 uni=[],
 dicas=['Ponha vida em todas as peças de equipamento.', 'No Lab, leve um Elemental Hit para poder trocar pela versão of the Spectrum na fonte do final.'])

b('p1-concoction-pathfinder', slug='poisonous-concoction-of-bouncing-pathfinder-league-starter', tp='Poisonous Concoction · Desbravadora', t='Poisonous Concoction of Bouncing Pathfinder', dif='Médio',
 d='Frascos de veneno que quicam e envenenam o mesmo alvo várias vezes. Guia de havoc616 (Maxroll).',
 resumo='Poisonous Concoction of Bouncing é um ataque desarmado que joga um frasco que explode em área e depois quica em direções aleatórias. Um frasco só acerta e envenena o mesmo inimigo de 5 a 10 vezes ou mais. Você sobe com a Poisonous Concoction normal e troca para a of Bouncing depois do Merciless Lab.',
 fortes=['Muito dano de veneno', 'Não precisa de itens únicos', 'Ótima para pegar as 4 Voidstones'],
 atencao=['Defesa depende de evasão e posicionamento no começo', 'Precisa de Phasing (Quartz Flask) quando o Withering Step não estiver ativo'],
 jogar=['Para limpar: ataque cada grupo e passe por dentro com Plague Bearer e Withering Step ativos.', 'Para chefes: ataque sem parar e ative o Plague Bearer quando ele chegar no máximo.', 'Aplique Despair no alvo.', 'Sniper\'s Mark + Mark On Hit divide os projéteis e gera Frenzy Charges.', 'Use Malevolence como aura principal.'],
 asc=[['Master Toxicist','No Normal Lab: mais limpeza e mais dano em chefes.'],['Nature\'s Reprisal','No Cruel Lab: aplica Wither e aumenta o efeito dele.'],['Nature\'s Adrenaline','No Merciless Lab: frascos quase sempre ativos.'],['Nature\'s Boon','No Uber Lab: frascos mais fortes.']],
 uni=[],
 dicas=['Jogadores experientes podem ascender como Deadeye (Gathering Winds) no Normal Lab para correr mais rápido na campanha.'])

b('p1-defiler-necromancer', slug='wretched-defiler-spectre-necromancer-league-starter', tp='Wretched Defiler Spectres · Necromante', t='Wretched Defiler Spectre Necromancer', dif='Médio',
 d='Espectros que enchem a tela de projéteis elétricos. Guia de Shayd (Maxroll).',
 resumo='Build de lacaios com uma das melhores velocidades de limpeza do jogo. Cada Wretched Defiler (um tipo de Spectre) dispara 9 projéteis elétricos que atravessam e voltam pelos inimigos. É muito resistente e quase não pede botões. Você passa a campanha com Absolution e troca para os Spectres nos mapas.',
 fortes=['Limpeza excelente', 'Muito resistente', 'Poucos botões'],
 atencao=['Os Wretched Defilers precisam de investimento para ficarem bons', 'Tela cheia de efeitos'],
 jogar=['Act 1: Flame Wall e Holy Flame Totem carregam você.', 'Pegue Absolution antes de lutar contra Merveil (recompensa de "The Siren\'s Cadence").', 'Absolution invoca Sentinels a partir dos inimigos mortos: eles fazem a maior parte do dano na campanha. Use a cada 15-20 s.', 'Nos mapas, troque para Raise Spectre com os Wretched Defilers.', 'Use Desecrate + Bone Offering para gerar corpos e defesa.'],
 asc=[['Commander of Darkness','Ajuda a fechar as resistências suas e dos lacaios, e dá dano a eles.'],['Mindless Aggression','Lacaios mais resistentes e com mais dano.'],['Bone Barrier','Uma das melhores recuperações para builds de lacaio e redução de dano físico.']],
 uni=[['Mahuxotl\'s Machination','Escudo único com ótima sinergia com o Bone Barrier.']],
 dicas=['Antes dos Defilers, você usa Forged Frostbearers como Spectres.'])

b('p1-ice-nova-elementalist', slug='ice-nova-elementalist-league-starter', tp='Ice Nova · Elementalista', t='Ice Nova Elementalist', dif='Fácil',
 d='Explosões de gelo em volta de você, sem precisar mirar. Guia de aer0 (Maxroll).',
 resumo='Build de gelo explosiva que limpa telas inteiras. O Ice Nova cria uma explosão de frio em 360°, congelando e desacelerando os inimigos, o que alimenta as explosões do Herald of Ice. A defesa vem de congelar os inimigos, de um bom total de vida e Energy Shield, e de bloqueio de ataques e magias.',
 fortes=['Não precisa mirar', 'Jogo rápido', 'Limpa a tela inteira', 'Congelamento como defesa'],
 atencao=['Não é das melhores contra chefes de endgame', 'Não aguenta ficar parado apanhando de chefe'],
 jogar=['Entre no meio dos grupos e use Ice Nova: tudo se estilhaça.', 'Use Vaal Ice Nova para limpar áreas enormes (ótimo em Legion).', 'Mantenha Arcane Surge num level baixo no começo para ficar sempre ativo.', 'Purity of Elements impede congelamento em você e dá resistências.', 'Ative os Golems: eles revivem sozinhos.'],
 asc=[['Liege of the Primordial','Pegue primeiro, ao chegar no Act 4 (quest "Breaking the Seal"): Golems que revivem sozinhos.'],['Shaper of Storms','Grande dano e todo dano pode eletrocutar (Shock).'],['Mastermind of Discord','Mais Exposure: pegue a Cold Mastery de Exposure on hit.'],['Heart of Destruction','Por último: área enorme e 30% mais dano contra inimigos únicos.']],
 uni=[],
 dicas=['O Intensify Support entra junto com a Caster Mastery de +1 Intensity.', 'Haste pede muita Dexterity: suba quando puder, sem estresse.'])

b('p1-ed-contagion-occultist', slug='essence-drain-contagion-occultist-league-starter', tp='Essence Drain Contagion · Ocultista', t='Essence Drain Contagion Occultist', dif='Médio',
 d='Caos que se espalha de monstro em monstro em reação em cadeia. Guia de Goratha (Maxroll).',
 resumo='A Ocultista é ótima contra grupos densos: o Contagion espalha o Essence Drain sempre que um monstro morre, e a reação em cadeia mata monstros a várias telas de distância. A defesa vem de muito Energy Shield (Vile Bastion) e bloqueio com cajado. Na campanha você sobe com Spellslinger; no endgame a build escala acumulando Power Charges.',
 fortes=['Ótima contra grupos densos', 'Muito Energy Shield', 'Escala forte no endgame'],
 atencao=['Campanha com setup diferente (Spellslinger)', 'Pede itens específicos para o topo (Cane of Unravelling)'],
 jogar=['No começo, Kinetic Bolt para monstros fracos; Holy Flame Totem e Flame Wall para chefes.', 'Use Precision: a Bruxa tem pouca precisão.', 'No level 12, troque para Kinetic Fusillade.', 'No 28, use o Spellslinger: Contagion + Essence Drain disparados pelo ataque da varinha (Frenzy).', 'No endgame: Contagion no grupo, Essence Drain em seguida, e o caos se espalha.'],
 asc=[['Vile Bastion','No primeiro Lab: sustento de "mana" com Eldritch Battery e imunidade a stun.'],['Void Beacon','No segundo Lab: reduz as resistências dos inimigos.'],['Withering Presence','No terceiro Lab: muita resistência a caos e Wither automático.']],
 uni=[['Cane of Unravelling','Cajado que, com Forbidden Power, dá muita área, dano e velocidade.'],['Badge of the Brotherhood','Melhoria para depois.']],
 dicas=['No endgame, a build acumula Power Charges para escalar.'])

b('p1-holy-flame-hierophant', slug='holy-flame-totem-hierophant-league-starter', tp='Holy Flame Totem · Hierofante', t='Holy Flame Totem Hierophant', dif='Fácil',
 d='Totens que lançam fogo sagrado em cone, seguros e baratos. Guia de aer0 (Maxroll).',
 resumo='Equilíbrio entre dano, limpeza e defesa com orçamento baixo. O Holy Flame Totem dispara projéteis de fogo num cone enorme, cuidando de grupos e chefes. O Hierofante ganha muito dano e recuperação com Ritual of Awakening a cada totem colocado. Você coloca os totens e continua se movendo, desviando dos ataques.',
 fortes=['Jogo seguro', 'Boa mitigação e esquiva', 'Ótima limpeza', 'Ótimo dano em chefes'],
 atencao=['Jogar com totens não agrada a todos', 'Não aguenta ficar parado apanhando'],
 jogar=['Pegue o Holy Flame Totem no level 4: é a skill do endgame desde já.', 'No começo, complete o dano com Purifying Flame. Fique no Consecrated Ground para regenerar vida.', 'No level 16, troque o Purifying Flame por minas de Wave of Conviction (Blastchain Mine).', 'Coloque um Flame Wall entre os totens e os inimigos para dano extra.', 'Coloque totens de Searing Bond pelo caminho para manter o dano e a recuperação no máximo.'],
 asc=[['Pursuit of Faith','Um totem a mais e totens mais rápidos.'],['Ritual of Awakening','Muito dano, mana e vida por totem colocado.'],['Arcane Blessing','Dano, velocidade de conjuração e mana com Arcane Surge.'],['Conviction of Power','Por último: Power e Endurance Charges permanentes.']],
 uni=[],
 dicas=['O Holy Flame Totem ganha projéteis ao subir de level: busque Projectile Speed (a qualidade da gema dá).'])

b('p1-storm-brand-inquisitor', slug='storm-brand-inquisitor-league-starter', tp='Storm Brand · Inquisidor', t='Storm Brand Inquisitor', dif='Médio',
 d='Marcas elétricas com críticos que ignoram resistências. Guia de Velyna (Maxroll).',
 resumo='O Inquisidor usa críticos e dano elemental: seus críticos ignoram as resistências dos inimigos, o que facilita os chefes, e o Consecrated Ground por onde você anda regenera vida e protege de maldições. O Storm Brand gruda num inimigo e causa dano nele e em volta por um tempo. A build vai suave do Act 1 ao endgame.',
 fortes=['Críticos ignoram resistências', 'Proteção contra maldições', 'Escala suave do Act 1 ao endgame'],
 atencao=['Pede muita Intelligence e Strength', 'Variante final usa Blood Magic (vida no lugar de mana)'],
 jogar=['Até o level 12: Freezing Pulse, com Holy Flame Totem e Flame Wall.', 'Pegue o Storm Brand no fim do Act 1 e adicione Added Lightning Damage e Arcane Surge.', 'As marcas grudam nos inimigos próximos: por padrão, 3 marcas e uma por inimigo.', 'Velocidade de conjuração aumenta a colocação e a frequência do dano.', 'Fique parado quando puder para ganhar o Consecrated Ground do Sanctuary.'],
 asc=[['Righteous Providence','Caminho para o Inevitable Judgement e muita chance de crítico.'],['Inevitable Judgement','Críticos ignoram as resistências elementais.'],['Sanctuary','Consecrated Ground quando parado, com efeito maior.'],['Pious Path','O Consecrated Ground também regenera Energy Shield.']],
 uni=[],
 dicas=['Com Inevitable Judgement, Conductivity e Lightning Penetration perdem valor.'])

b('p1-facebreaker-luminary', slug='facebreaker-luminary-league-starter', tp='Facebreaker · Notável', t='Facebreaker Luminary', dif='Médio',
 d='Sem arma, com luvas Facebreaker e um Mercenário. Dano absurdo. Guia de Shayd (Maxroll).',
 resumo='Junta dano enorme e muita resistência de um jeito simples. O Earthshatter bate no chão e cria espinhos que explodem quando você usa um Warcry. As luvas Facebreaker dão até 1000% mais dano físico corpo a corpo, mas você não pode usar arma. Como Luminary, você contrata de vez um Mercenário Swiftblade que usa Rallying Cry, e ganha parte do dano da arma dele. É como juntar seis machados de duas mãos e ainda usar escudo.',
 fortes=['Dano enorme', 'Muito resistente', 'Derruba chefes finais com o Mercenário', 'Ótima progressão'],
 atencao=['Depende do Mercenário', 'Troca de ascendência no meio (Luminary Swap)'],
 jogar=['Act 1: Spectral Throw (o Scion já começa com ele). Mantenha o Frostblink no level 1.', 'Level 12: Sunder (quest "The Siren\'s Cadence"). Compre o Earthshatter e suba na arma secundária.', 'Use Intimidating Cry para os próximos dois Sunders darem dano dobrado. Não use Leap Slam entre eles.', 'Nos mapas: Earthshatter e um Warcry para explodir os espinhos.'],
 asc=[['Força, Destreza e ponto passivo','Primeiro Lab: só melhora daqui.'],['Slayer, Destreza e Inteligência','Cruel Lab: o "Overleech" do Slayer deixa tudo confortável e o Culling dá ~11% mais dano.'],['Saboteur e ponto passivo','Mais área e recuperação de cooldown para os espinhos.']],
 uni=[['Facebreaker','Luvas com até 1000% mais dano físico corpo a corpo, sem arma.']],
 dicas=['O guia tem uma variante "Echoes" para o topo do endgame.'])
