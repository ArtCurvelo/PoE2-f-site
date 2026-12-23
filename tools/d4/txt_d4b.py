# Textos em PT das 14 builds novas de Diablo IV (Season 16 · Tyrael's Gambit). Fonte: guias de endgame do Maxroll.
B={}
def b(id,**k):B[id]={**dict(tipo='endgame',comecar=[],par=''),**k}

b('d4-frenzy-barbarian',slug='frenzy-barbarian-guide',cls='Barbarian',tp='Frenzy · Bárbaro',t='Frenzy Barbarian',sk='Frenzy',dif='Fácil',
 d='Só ataque básico: Frenzy arremessado que atravessa tudo. Guia de Beatdropper (Maxroll).',
 resumo='Na Season 16 o Frenzy voltou como o ataque básico mais forte do Bárbaro, graças a correções de bugs que o deixaram compatível com os únicos de skill básica e a buffs para quem usa duas armas. A build usa só o ataque básico, na variante Frenzy: Throwing, que arremessa projéteis em forma de serra que atravessam os inimigos. As Hooves of the Mountain God dão dano em área aos projéteis, que ainda se repetem nos alvos marcados pelas Paingorger\'s Gauntlets. A Shard of Verathiel aumenta muito o dano em troca de Fury, e o Aspect of Limitless Rage cobre esse custo.',
 fortes=['Fácil de jogar','Não precisa de skill geradora','Dano alto'],
 atencao=['Depende de gerar muita Fury','Precisa de alguns únicos específicos'],
 jogar=['Abra com Wrath of the Berserker, Challenging Shout e War Cry assim que voltarem do cooldown.','Depois, segure Frenzy o tempo todo.','Use Mighty Throw sempre que estiver disponível.','Toque Rallying Cry uma vez a cada Mighty Throw.','Wrath of the Berserker dá cerca de 30% de dano a mais e gera Unstoppable, Berserking e Overpower: mantenha sempre ativo.'],
 skills={'Frenzy':'Seu ataque principal: arremessa serras que atravessam os inimigos.','Mighty Throw':'Arremesso forte; use no cooldown.','Rallying Cry':'Grito de Fury e velocidade; toque a cada Mighty Throw.','War Cry':'Grito de dano.','Weaken':'Enfraquece os inimigos próximos.','Wrath of the Berserker':'Ultimate: mais dano e Unstoppable.'},
 uni={'Hooves of the Mountain God':'Botas que dão dano em área aos projéteis.','Paingorger\'s Gauntlets':'Luvas que repetem o dano nos alvos marcados.','Shard of Verathiel':'Arma com muito dano extra em troca de Fury.','Tuskhelm of Joritz the Mighty':'Elmo de dano com Berserking.'},
 asp={},dicas=['Pegue a variante Wrath of the Berserker: Fury Generation para encher o Aspect of Limitless Rage mais rápido.','Challenging Shout com o upgrade Bawl e o nó Weaken dá defesa e ainda reduz o cooldown do Wrath com o Glyph Marshal.'])

b('d4-rend-barbarian',slug='rend-barbarian-guide',cls='Barbarian',tp='Rend · Bárbaro',t='Rend Barbarian',sk='Rend',dif='Média',
 d='Rend à distância com queimadura e sangramento que duram até 75 segundos. Guia de snail (Maxroll).',
 resumo='Depois de anos fraco, o Rend ficou ótimo com a Lord of Hatred. A variante Scorching transforma o Rend num ataque à distância com muito dano de queimadura (Burning), e o Ring of the Ravenous com o Leap: Mosh aplica muito sangramento (Bleeding). A build aumenta o dano por tempo (Damage Over Time) e a duração: com Wanton Rupture Aspect, Ring of the Ravenous e Shattered Vow, o Rend passa de 5 para até 75 segundos. Quando a barra de vida inteira do alvo está coberta por queimadura ou sangramento, a Shattered Vow executa o inimigo.',
 fortes=['Ataca de longe','Dano enorme ao longo do tempo','Executa inimigos com a Shattered Vow'],
 atencao=['Dano demora a acumular','A Shattered Vow é um Mythic'],
 jogar=['Rend é sua skill principal; com Scorching ele ataca de longe: aproveite para ficar seguro.','Rallying Cry a cada 4 segundos: velocidade e o custo de Fury fica quase zero.','War Cry sempre que voltar do cooldown.','Challenging Shout com Raging é outra explosão de fogo; troque por Bawl se precisar de defesa.','Use Leap para se mover e, na variante de sangramento, aplicar o Mosh.'],
 skills={'Rend':'Sua skill principal: corte que causa dano ao longo do tempo.','Leap':'Salto para se mover.','Fortify':'Ganha Fortify para se proteger.','Challenging Shout':'Grito de defesa (ou explosão de fogo com Raging).','Weaken':'Enfraquece os inimigos.','Wrath of the Berserker':'Ultimate: mais dano e Unstoppable.'},
 uni={'Shattered Vow':'Mythic: executa inimigos cobertos de dano ao longo do tempo.','Ring of the Ravenous':'Anel que aumenta muito a duração do Rend e o sangramento.','Rage of Harrogath':'Peitoral de dano do Bárbaro.','Tuskhelm of Joritz the Mighty':'Elmo de dano com Berserking.','Fists of Fate':'Luvas de dano variável muito alto.'},
 asp={'Wanton Rupture Aspect':'Aumenta a duração do Rend.'},dicas=['O guia tem duas versões: fogo (Scorching) e sangramento (Mosh). Escolha uma e siga os itens dela.'])

b('d4-blizzard-sorcerer',slug='blizzard-sorcerer-guide',cls='Sorcerer',tp='Blizzard · Mago',t='Blizzard Sorcerer',sk='Blizzard',dif='Fácil',
 d='Blizzard que vira tempestade de raios (Static Field): área enorme e poucos requisitos. Guia de Northwar (Maxroll).',
 resumo='A build usa o clássico Blizzard com a variante Static Field, que o transforma numa tempestade de raios muito curta. Comparado ao Blizzard normal, causa mais dano e mais rápido, sem precisar acumular em cada grupo. Por ser uma skill de Shock, também aproveita o Aspect of Splintering Energy e o Unstable Currents. Tem área enorme e funciona de longe. Com Ice Armor, Raiment of the Sea e 3 peças do Phoba of the Threefold, não é frágil.',
 fortes=['Área enorme','Poucos requisitos','Bom dano'],
 atencao=['Pode parecer frágil','Animação travada','Muita poluição visual'],
 jogar=['Blizzard é sua fonte de dano: use em tudo.','Unstable Currents é um buff grande com cooldown longo: guarde para chefes.','Ice Armor é a defesa principal: use o tempo todo.','Mantenha sempre uma Hydra ativa: ajuda na redução de cooldown e na cura.','Familiar dá mais redução de cooldown: use no cooldown. Teleport de preferência só com Overpower.'],
 skills={'Blizzard':'Sua skill de dano (variante Static Field).','Hydra':'Ajuda na redução de cooldown e cura.','Familiar':'Mais redução de cooldown.','Teleport':'Mobilidade principal.','Ice Armor':'Defesa principal.','Unstable Currents':'Ultimate: buff grande para chefes.'},
 uni={'Raiment of the Sea':'Peitoral defensivo da build.','Crown of Lucion':'Elmo de dano.','Tibault\'s Will':'Calça com dano e recurso.','Orsivane':'Arma única da build.','Tal Rasha\'s Iridescent Loop':'Anel com dano por elemento.','Phoba of the Threefold':'Set de Charms do Talisman com 3 peças.'},
 asp={},dicas=['O Unstable Currents para de escalar no rank 31: se tiver ranks de Shock nos Charms, passe os pontos extras para outra skill.'])

b('d4-meteor-sorcerer',slug='meteor-sorcerer-guide',cls='Sorcerer',tp='Meteor · Mago',t='Meteor Sorcerer',sk='Meteor',dif='Média',
 d='Chuva de meteoros: 21 objetos caindo do céu a cada Meteor. Guia de Northwar (Maxroll).',
 resumo='A build maximiza a quantidade de Meteors e Meteorites caindo do céu. A Starfall Coronet faz cada Meteor virar 3, e a variante Air Burst adiciona mais 6 Meteorites menores a cada um: 21 objetos por botão. Com o Meteor Enchantment e o set Berú of the Threefold, os meteoros caem até sem você apertar. O upgrade Resource Damage Bonus dá muito mais dano, mas gasta muita Mana: para isso você precisa de um Seal Legendary (ou item Horadric) com Mana ao ativar uma skill Mastery.',
 fortes=['Visual incrível','Dano em área enorme','Meteoros automáticos'],
 atencao=['Gasta muita Mana','Precisa do Seal certo','Timing do Teleport com Overpower'],
 jogar=['Meteor é seu dano principal: use em tudo.','Depois de lançar Meteor, espere meio segundo pelo Overpower e use Teleport 2 ou 3 vezes seguidas.','Mantenha Ice Armor ativo o máximo possível.','Blizzard aplica Vulnerable; normalmente o set Berú of the Threefold lança sozinho, mas aperte quando o set estiver em cooldown.','Inferno é o ultimate para chefes.'],
 skills={'Meteor':'Seu dano principal.','Blizzard':'Aplica Vulnerable.','Ball Lightning':'Skill de apoio da build.','Teleport':'Mobilidade com Overpower.','Ice Armor':'Defesa principal.','Inferno':'Ultimate.'},
 uni={'Starfall Coronet':'Elmo que faz cada Meteor virar 3.','Raiment of the Infinite':'Peitoral que puxa os inimigos com o Teleport.','Tibault\'s Will':'Calça com dano e recurso.','Esu\'s Heirloom':'Botas com velocidade e crítico.','Banished Lord\'s Talisman':'Amuleto de dano.','Phoba of the Threefold':'Set de Charms do Talisman.'},
 asp={},dicas=['Atenção: com a Starfall Coronet o Meteor consome todo o Overpower ao lançar.'])

b('d4-lightning-storm-druid',slug='lightning-storm-druid-guide',cls='Druid',tp='Lightning Storm · Druida',t='Lightning Storm Druid',sk='Lightning Storm',dif='Fácil',
 d='Tempestade de raios que vira um único raio gigante (Omnibolt). Guia de Avarilyn (Maxroll).',
 resumo='O Lightning Storm Druid é ótimo para eliminar grupos de monstros com ataques de área grande e faz todo o conteúdo de endgame com conforto. A build usa a variante Omnibolt, que transforma os raios do Lightning Storm num único raio enorme. Com bastante redução de cooldown, o Grizzly Rage: Cornered Beast fica sempre ativo, o que deixa a build consistente até contra chefes.',
 fortes=['Ótima área','Bem resistente','Fácil de jogar'],
 atencao=['Às vezes travada','Depende de cooldowns','No começo depende de Spirit'],
 jogar=['Lance Lightning Storm nos grupos: é seu dano principal.','Mantenha Grizzly Rage ativo o tempo todo.','Use Blood Howl para recuperar Spirit e vida.','Debilitating Roar para reduzir o dano recebido.','Wolves e Ravens dão dano e efeitos extras.'],
 skills={'Lightning Storm':'Seu dano principal (variante Omnibolt).','Wolves':'Lobos que ajudam no dano.','Blood Howl':'Recupera Spirit e vida.','Grizzly Rage':'Ultimate: manter sempre ativo.','Debilitating Roar':'Reduz o dano recebido.','Ravens':'Corvos de apoio.'},
 uni={'Ifeh\'s Dire Totem':'Arma que melhora o Grizzly Rage.','Dark Howl':'Luvas da build.','Tibault\'s Will':'Calça com dano e recurso.','Dirge of Airidah':'Charm único do Talisman.'},
 asp={},dicas=['Busque redução de cooldown em todos os itens que puder: é o que mantém o Grizzly Rage.'])

b('d4-tornado-druid',slug='tornado-druid-guide',cls='Druid',tp='Tornado · Druida',t='Tornado Druid',sk='Tornado',dif='Fácil',
 d='Corredores cheios de tornados enquanto você continua andando. Guia de pandaglassjaw (Maxroll).',
 resumo='O Tornado Druid é fraco no começo, mas gera Spirit suficiente para maximizar o bônus do Phoba of the Storm Shepherd quando chega no Lust for Carnage e consegue o Malefic Crescent. É fácil de jogar: você enche os corredores de Tornado sem parar de andar. O Ifeh\'s Dire Totem libera o Grizzly Rage como Dire Werewolf, com muitos multiplicadores de dano.',
 fortes=['Pode jogar de longe','Estilo tranquilo','Visual satisfatório'],
 atencao=['Fraco no começo','Pede bons itens','Os tornados nem sempre seguem os inimigos'],
 jogar=['Lance Cataclysm sempre que estiver disponível.','Gire entre Tornado (dano) e Wind Shear (Barrier e Spirit).','Use Rabies nos Elites e inimigos com muita vida.','Earthen Bulwark para Barrier ou Unstoppable.','Trample para se mover ou ficar Unstoppable.'],
 skills={'Tornado':'Seu dano principal.','Debilitating Roar':'Reduz o dano recebido.','Trample':'Mobilidade e Unstoppable.','Wolves':'Lobos de apoio.','Cyclone Armor':'Defesa com vento.','Grizzly Rage':'Ultimate com o Ifeh\'s Dire Totem.'},
 uni={'Malefic Crescent':'Amuleto que ativa o Blood Howl e envenena os inimigos.','Ifeh\'s Dire Totem':'Libera o Grizzly Rage como Dire Werewolf.','Temerity':'Calça que dá Barrier com a cura.','Fleshrender':'Arma da build.','Dark Howl':'Luvas da build.'},
 asp={},dicas=['Spirit Boons: Deer (Forest Stride ou Advantageous Beast) para velocidade, Eagle (Avian Wrath) para dano, Wolf (Calamity) e Snake (Calm Before the Storm) para o Cataclysm.','Para empurrar (push), o Phoba of the Old Mountain junta os inimigos e aplica Petrify.'])

b('d4-blessed-hammer-paladin',slug='blessed-hammer-paladin-guide',cls='Paladin',par='d4-blessed-hammer-paladin-leveling',tp='Blessed Hammer · Paladino',t='Blessed Hammer Paladin',sk='Blessed Hammer',dif='Fácil',
 d='O "Hammerdin" clássico: martelos girando em volta de você. Guia de AoinoMiku (Maxroll).',
 resumo='O Blessed Hammer vem do clássico Hammerdin do Diablo 2. Aqui, com o Disciple\'s Halo, os martelos não só giram em espiral: eles seguem seu personagem, que vira um redemoinho de destruição. O Herald\'s Morningstar dá ótimo dano, mas a diversão começa com o anel Argent Veil, que lança Blessed Hammer sozinho. Com Arbiter of Justice e o novo Berú of Light\'s Epiphany, você fica transformado em Arbiter o tempo todo e vira uma das builds de Paladino mais rápidas.',
 fortes=['Hammerdin clássico','Jogo fluido','Ótima para farmar rápido'],
 atencao=['Depende de Barrier','Sempre em movimento','Pouca regeneração de vida'],
 jogar=['Nunca deixe o Arbiter of Justice acabar: busque redução de cooldown e duração se não conseguir manter.','Segure Blessed Hammer para causar dano.','Use Fanaticism Aura no cooldown (Vulnerable com Exploit).','Defiance Aura sempre que for atordoado (stun).','Aegis no cooldown para ter 100% de bloqueio. Falling Star para pular buracos e se mover.'],
 skills={'Blessed Hammer':'Seu dano principal.','Falling Star':'Mobilidade.','Fanaticism Aura':'Aplica Vulnerable.','Defiance Aura':'Use quando for atordoado.','Aegis':'100% de bloqueio.','Arbiter of Justice':'Ultimate: manter sempre ativo.'},
 uni={'Argent Veil':'Anel que lança Blessed Hammer sozinho.','Herald\'s Morningstar':'Arma com ótimo dano.','Crown of Lucion':'Elmo de dano.','Herald of Zakarum':'Escudo único do Paladino.','Fists of Fate':'Luvas de dano variável muito alto.','Tibault\'s Will':'Calça com dano e recurso.'},
 asp={},dicas=['Com todas as peças montadas, basta segurar Blessed Hammer e apertar Evade sem parar.','Use a build de leveling de Blessed Hammer ao lado para chegar ao level 70.'])

b('d4-zeal-paladin',slug='zeal-paladin-guide',cls='Paladin',tp='Zeal · Paladino',t='Zeal Paladin',sk='Zeal',dif='Média',
 d='Golpes rápidos em sequência com arma de duas mãos, sem escudo. Guia de AoinoMiku (Maxroll).',
 resumo='O Zeal Paladin usa ataques corpo a corpo de vários golpes que destroem tudo à frente. O Death or Glory fortalece o Zeal e o transforma numa skill de área, com mais dano e chance de crítico. Com a Red Sermon, o Zeal vira uma das poucas builds de Paladino sem escudo, usando arma de duas mãos. É tudo sobre bater rápido sem parar: acumule velocidade de ataque e sinergias como Jacques\' Fervor e Zealot\'s Covenant.',
 fortes=['Ótima área','Jogo suave','Estilo zelote de verdade'],
 atencao=['Pouca sobrevivência','Sempre em combate','Depende de cooldowns'],
 jogar=['Segure Zeal para causar dano.','O Rally é usado sozinho a cada 6 segundos pelo set Berú of Dauntless Faith.','Use Fanaticism Aura no cooldown: Vulnerable e ativa a Crown of Lucion.','Defiance Aura quando for atordoado; Holy Light Aura dá cura extra.','Falling Star para se mover; Consecration quando precisar ficar parado mais de 1 ou 2 segundos.'],
 skills={'Death or Glory':'Fortalece o Zeal e dá área.','Falling Star':'Mobilidade.','Fanaticism Aura':'Vulnerable e ativa a Crown of Lucion.','Defiance Aura':'Use quando for atordoado.','Holy Light Aura':'Cura extra e Judgement.','Zenith':'Ultimate.'},
 uni={'Red Sermon':'O centro de qualquer build de Zeal.','Crown of Lucion':'Elmo de dano.','Fists of Fate':'Luvas de dano variável muito alto.'},
 asp={},dicas=['Busque velocidade de ataque em todos os itens: a build é toda sobre bater rápido.'])

b('d4-barrage-rogue',slug='barrage-rogue-guide',cls='Rogue',tp='Barrage · Renegado',t='Cold Barrage Rogue',sk='Barrage',dif='Fácil',
 d='Arco que cobre a tela de flechas, estilo metralhadora. Guia de DiEoxidE (Maxroll).',
 resumo='Se você procura um Rogue estilo multishot, é este. O Barrage acerta a tela inteira com flechas, como uma metralhadora, num estilo de arqueiro de verdade. A área é enorme, mas o dano em alvo único é mais fraco, então você precisa de um personagem bem forte para enfrentar chefes com conforto. A Windforce, apesar de icônica, não é forte o bastante para esta build.',
 fortes=['Área enorme','Rotação fácil','Ótima para farmar rápido'],
 atencao=['Fraca em alvo único','Falta Energy no começo','A Windforce não serve'],
 jogar=['Segure Barrage para causar dano.','Use Cold Imbuement para congelar e aplicar Vulnerable.','Dash e Shadow Step para se mover entre grupos.','Concealment para Stealth e Unstoppable.','Heartseeker ajuda a gerar recurso e marcar o alvo.'],
 skills={'Barrage':'Seu dano principal.','Heartseeker':'Gera recurso e marca o alvo.','Dash':'Mobilidade.','Shadow Step':'Mobilidade e posicionamento.','Concealment':'Stealth e Unstoppable.','Cold Imbuement':'Congela e aplica Vulnerable.'},
 uni={'Scoundrel\'s Kiss':'Charm único que dá um buff de dano grande junto com o Ferocious Aspect.','Condemnation':'Luvas da build.','Etna\'s Lost Dagger':'Arma da build.','Shrouded Gift':'Calça da build.','Crown of Lucion':'Elmo de dano.','Gladiator\'s Triumph':'Item único da build.'},
 asp={'Ferocious Aspect':'Muita velocidade de ataque.'},dicas=['Nos itens, busque chance de causar dano de fogo, raio, sombra ou veneno (qualquer um, menos gelo e físico).','Mantenha Dark Shroud na barra até completar o set de 5 Charms Narrow Eye.'])

b('d4-penetrating-shot-rogue',slug='penetrating-shot-rogue-guide',cls='Rogue',tp='Penetrating Shot · Renegado',t='Poison Penetrating Shot Rogue',sk='Penetrating Shot',dif='Média',
 d='Você e seus clones viram torres de veneno que atiram de longe. Guia de Mattias (Maxroll).',
 resumo='Se você quer cobrir a tela de projéteis de veneno, esta build é para você. Com a variante Shadow Shot, você e seus clones do Penetrating Shot viram torres móveis que destroem tudo de longe com Poison Imbuement. É ótima até contra chefes, porque o dano não depende de controle de grupo, ao contrário de várias builds de gelo. Faz todo o conteúdo sem itens especiais.',
 fortes=['Visual divertido','Fácil de equipar','Dano alto'],
 atencao=['Muitos botões','Gasta muita Energy','Mobilidade média'],
 jogar=['Dash e Shadow Step entre grupos de monstros.','Shadow Clone para ficar Unstoppable e aumentar o dano.','Mantenha Poison Imbuement sempre ativo: acertar inimigos com ele reduz o cooldown.','Ataque com Penetrating Shot o máximo possível.','Concealment para Stealth, Unstoppable e derrubar inimigos.'],
 skills={'Penetrating Shot':'Seu dano principal (variante Shadow Shot).','Shadow Clone':'Clone que atira junto e dá Unstoppable.','Shadow Step':'Mobilidade.','Dash':'Mobilidade.','Concealment':'Stealth e Unstoppable.','Poison Imbuement':'Veneno nos ataques: mantenha sempre ativo.'},
 uni={'Cowl of the Nameless':'Elmo da build.','Etna\'s Lost Dagger':'Arma da build.','Fists of Fate':'Luvas de dano variável muito alto.','Shrouded Gift':'Calça da build.'},
 asp={'Aspect of Imitated Imbuement':'O Aspect mais importante da build.'},dicas=['Além do Aspect of Imitated Imbuement, use Aspects de dano genéricos como Aspect of Alchemical Advantage e Aspect of Malice.','O set Spellbound Steel dá Shadow Imbuement.'])

b('d4-apocalypse-warlock',slug='apocalypse-warlock-guide',cls='Warlock',tp='Apocalypse · Bruxo',t='Apocalypse Warlock',sk='Annihilation',dif='Média',
 d='Acumula Apocalypse com correntes e solta explosões que limpam a tela. Guia de wudijo (Maxroll).',
 resumo='A build usa Umbral Chains: Chain Whips para acumular cargas de Apocalypse rápido e soltar uma explosão enorme de Annihilation a cada poucos segundos, que evapora telas inteiras. Escala dano de fogo e sinergias de Overpower e, no fim, usa o set Rite of the Nameless. É uma potência de área que faz tudo no jogo.',
 fortes=['Explosões enormes','Fica forte rápido','Área gigantesca'],
 atencao=['Build de combo','O dano precisa acumular','Mobilidade média'],
 jogar=['Ative Command Valloch no começo de cada corrida e a cada ~20 segundos (recurso e Overpower).','Spam de Umbral Chains para acumular Apocalypse; com 200 cargas, solte a explosão.','Sigil of Chaos no cooldown (automático com 5 peças do Rite of the Nameless).','Gere recurso com Doom quando precisar.','Nether Step para se mover e sair de controle de grupo.'],
 skills={'Endless Barrage':'Skill de dano extra.','Umbral Chains':'Acumula as cargas de Apocalypse.','Command Valloch':'Recurso e Overpower.','Weaken':'Enfraquece os inimigos.','Nether Step':'Mobilidade e sai de controle de grupo.','Annihilation':'A explosão final que limpa a tela.'},
 uni={'Hands of the Worldbreaker':'O item principal: muito dano e sinergia com Sigils. Busque logo.','Fleshwrit Carapace':'Peitoral da build.','Scepter of the Three':'Arma da build.','Temerity':'Calça que dá Barrier com a cura.','Moloch\'s Beating Flame':'Amuleto da build.','The Hemat Stone':'Charm único do Talisman.'},
 asp={'Aspect of Accursed Touch':'Vulnerable quase permanente.','Misanthropic Aspect':'Defesa e recuperação de Dominance ao levar dano.'},dicas=['Por causa do Scorching Fragment, você precisa de alguma cura: de preferência Life on Hit na arma. O Undying Aspect ajuda até ter os atributos certos.'])

b('d4-minion-necromancer',slug='minion-necromancer-guide',cls='Necromancer',tp='Minions · Necromante',t='Minion Necromancer',sk='Skeleton Warriors',dif='Fácil',
 d='Exército de mortos-vivos com The Undercrown e The Hand of Naz. Guia de SerocIfkre (Maxroll).',
 resumo='O Minion Necromancer é uma das builds mais queridas e icônicas da classe. Com The Undercrown e The Hand of Naz, seu exército vira uma potência. Faz hordas, Pit e chefes casuais muito bem. A rotação ficou bem mais simples do que em temporadas anteriores, que exigiam muitos cliques para empurrar o conteúdo mais alto.',
 fortes=['Exército faz o trabalho','Faz todo o endgame','Rotação simples'],
 atencao=['O Aspect of the Great Feast gasta Essence rápido','Precisa de regeneração de Essence'],
 jogar=['Comece com Corpse Tendrils para juntar os monstros, ganhar crítico, Fortify e aplicar Vulnerable.','Ative Army of the Dead e mantenha para mais dano.','Iron Maiden cedo e com frequência para aplicar a maldição.','Ative o Golem para ficar Unstoppable e ganhar Ferocity na hora.','Só relance Skeleton Mage se algum morrer (é raro).'],
 skills={'Skeleton Warrior':'Guerreiros esqueletos: parte do seu exército.','Skeleton Mage':'Magos esqueletos de apoio.','Corpse Tendrils':'Junta os monstros e aplica Vulnerable.','Golem':'Unstoppable e Ferocity.','Sever':'Skill de dano extra.','Army of the Dead':'Ultimate de dano.'},
 uni={'The Undercrown':'Elmo que fortalece o exército.','The Hand of Naz':'Luvas centrais da build.','Bloodless Scream':'Arma da build.','Blood Moon Breeches':'Calça da build.','The Furnace':'Charm forte contra Elites e chefes (com Seal de 6 espaços).'},
 asp={'Aspect of the Great Feast':'Drena Essence rápido: precisa de regeneração de Essence.'},dicas=['Não precisa de velocidade de ataque: o Golem com ranks dá mais de 80% e a Ferocity mais 20%.','Phoba of the Waking Touch é o set de Charms com muito dano e defesa.'])

b('d4-blood-wave-necromancer',slug='blood-wave-necromancer-guide',cls='Necromancer',tp='Blood Wave · Necromante',t='Blood Wave Necromancer',sk='Blood Wave',dif='Fácil',
 d='Ondas de sangue que se cruzam em cima de você e puxam tudo. Guia de damn (Maxroll).',
 resumo='O Blood Wave é um clássico do Necromancer, com jogo rápido e visual muito satisfatório. A variante Hematolagnia transforma o Blood Wave numa skill Core, então dá para jogar com um botão só. Com o Kessime\'s Legacy, você cria duas ondas opostas que se cruzam em cima de você e puxam os monstros, que se desfazem no seu redemoinho de sangue. Na Season 16 ficou um pouco mais fraco, mas ainda passa por quase todo o conteúdo.',
 fortes=['Joga com um botão','Serve para todo conteúdo','Rápida e suave'],
 atencao=['Depende de itens','A versão de push usa outra variante (Path of Darkness) e outros itens'],
 jogar=['Abra com Decrepify (não precisa relançar).','Bone Prison a cada 10 segundos (aumenta a velocidade de lançamento).','Spam de Blood Wave: é o dano principal e já puxa os monstros.','Reap se precisar de Essence.','Blood Mist para defesa e mobilidade.'],
 skills={'Sever':'Skill de apoio.','Decrepify':'Maldição de utilidade.','Blood Wave':'Seu dano principal (variante Hematolagnia).','Bone Prison':'Prende os inimigos e dá velocidade de lançamento.','Reap':'Recupera Essence.','Blood Mist':'Defesa e mobilidade.'},
 uni={'Kessime\'s Legacy':'Calça que cria a segunda onda.','The Furnace':'Charm forte contra Elites e chefes.','Banished Lord\'s Talisman':'Amuleto de dano.','Red Blessing':'Charm único do Talisman.'},
 asp={},dicas=['Para empurrar a Pit, o guia troca para Blood Wave: Path of Darkness (dano de sombra ao longo do tempo), o que pede mudar equipamento e Paragon.'])

b('d4-stinger-spiritborn',slug='stinger-spiritborn-guide',cls='Spiritborn',par='',tp='Stinger · Natispírito',t='Stinger Spiritborn',sk='Stinger',dif='Difícil',
 d='"Bomba de veneno" com Stinger: o Spiritborn que mais empurra na Season. Guia de ignition (Maxroll).',
 resumo='Com o Potent Sting do Stinger, você explode uma "bomba de veneno" em todos os inimigos em volta e causa o dobro de dano nos envenenados que acerta diretamente. Com a variante Nimbostratal Strike, da Lord of Hatred, você empurra os níveis mais altos e apaga chefes como um mata-mosquito elétrico. Todos os seus acertos são críticos por causa do Rod of Kepeleke, um dos únicos mais fortes do jogo. Destrói o Torment 12 e farma todo o conteúdo.',
 fortes=['O Spiritborn que mais empurra na Season','Muita mobilidade','Ótima área'],
 atencao=['Muitos botões o tempo todo ("build piano")','Falta Vigor quando erra um inimigo','Para empurrar o máximo precisa trocar itens'],
 jogar=['Envenene os inimigos próximos com Withering Fist, Scourge e/ou Toxic Skin.','Lance The Devourer, Toxic Skin, Scourge e Ravager.','Spam de Stinger até os inimigos morrerem.','Use Withering Fist quando precisar repor Vigor.','Renove todas as skills assim que o cooldown acabar.'],
 skills={'Stinger':'Seu dano principal: a "bomba de veneno".','The Protector':'Defesa.','Armored Hide':'Defesa.','Scourge':'Envenena os inimigos próximos.','Ravager':'Dá redução de cooldown (Flurry of Claws).','Toxic Skin':'Envenena os inimigos próximos.'},
 uni={'Rod of Kepeleke':'Faz todos os acertos serem críticos. Um dos únicos mais fortes do jogo.','Harmony of Ebewaka':'Elmo da build.','Ring of the Midnight Sun':'Anel da build.','Hesha e Kesungi':'Item único da build.','Stone of Jordan':'Charm único do Talisman.','Sepazontec':'Charm único do Talisman.'},
 asp={},dicas=['Se está começando com a variante de Torment 1 e não entendeu a "bomba de veneno", veja o FAQ do guia e o guia de leveling de Stinger.'])
