# 隊伍資料（以 GameWith 標準配隊為主，2026-12 / Ver.7.2）
# team(id, 隊名, 評級, 標籤, slots, **選項)
#   隊名：'{key} 片語'；選項：sus=生存位格子, flex=隊上已有人負責生存時可改放的角色, note=說明, gw=GameWith 分組
T = []
def team(id, name, tier, tags, slots, **kw): T.append(dict(id=id, name=name, tier=tier, tags=tags, slots=slots, **kw))

# ======== GameWith 現環境最強 4 隊 ========
team('sandrone-sc','{sandrone} 星輝超導','S',['星輝','超導'],
  ['sandrone|wriothesley@2~.92|cyno@2~.88','odette|traveler-cryo~.85','yae|mitya@1~1|mitya~.92|alyosha~.85|fischl~.8','escoffier|nicole~.95|beidou@6~.9|qiqi@6~.9|alyosha~.88|diona@6~.85'],
  note='{sandrone}站場重擊召喚光束，{odette}把超導轉為星輝反應，{yae}掛雷。', gw='TOP4')
team('vesna-ssw','{vesna} 星輝擴散','S',['星輝','擴散'],
  ['vesna|mizuki@2~.88','faruzan@6|traveler-cryo~.9|sucrose~.85','odette|traveler-cryo~.88','vodyanitsa|traveler-cryo~.88|qiqi~.8|diona~.8'],
  note='{vesna}站場持續擴散冰元素觸發星輝，靠攻擊力縮放。', gw='TOP4')
team('zibai-lcr','{zibai} 月結晶','S',['月結晶','月兆'],
  ['zibai','linnea|zhongli~.88|chiori~.88|xilonen~.88','illuga@6|gorou@6~.95|illuga~.9|gorou~.85','columbina|aino~.85|yelan~.8|furina~.8'],
  note='岩打在水上產生月結晶；沒有{columbina}輸出會明顯下降。', gw='TOP4')
team('mavuika-melt','{mavuika} 融化（夜魂）','S',['融化','夜魂'],
  ['mavuika','citlali','iansan|xilonen~1|kazuha~.92|bennett~.95','chevreuse|bennett~1|xilonen~.98|iansan~.95|durin~.92|xiangling~.85'],
  note='{citlali}掛冰並降抗，{xilonen}減抗加治療，{bennett}加攻。', gw='TOP4')

# ======== 星輝（Stellar） ========
team('mitya-sc','{mitya} 星輝超導主C','A',['星輝','超導'],
  ['mitya','valeriy|diona@6~.9|beidou@6~.9|alyosha~.88','yae|fischl~.85|sucrose~.88','odette|traveler-cryo~.88|qiqi~.82|diona~.8'],
  note='{mitya}長按 E 進入站場模式，以精通縮放，需要較高充能。')
team('sandrone-mitya','{sandrone}＋{mitya} 後台星輝超導','A',['星輝','超導'],
  ['sandrone|wriothesley~.95|cyno~.9|traveler-cryo~.85','mitya','yae|alyosha~.88','odette|qiqi~.85'], noSustainOk=True)
team('mitya-f2p','{mitya} 平民星輝','B',['星輝','平民'],
  ['mitya','valeriy|fischl~.9|alyosha~.9|beidou~.9','diona|traveler-cryo~.95|qiqi~.95','sucrose'])
team('sandrone-f2p','{sandrone} 平民星輝','B',['星輝','平民'],
  ['sandrone','alyosha','diona@6|diona~.85|qiqi~.85','beidou@6|beidou~.8|fischl~.78'])
team('travcryo-ssw','{traveler-cryo} 星輝擴散','A',['星輝','擴散'],
  ['traveler-cryo','odette|alyosha~.85|qiqi~.85|nicole~.85|diona~.82|sucrose~.82|escoffier~.85|rosaria~.8','vesna|mizuki~.9|varka~.88|wanderer~.85|ifa~.82|heizou~.82|venti~.85','vodyanitsa|faruzan@6~.95|sucrose~.85|qiqi~.82|diona~.82|lanyan~.82'])
team('travcryo-sc','{traveler-cryo} 星輝超導','A',['星輝','超導'],
  ['traveler-cryo','odette','yae|mitya~1|beidou@6~.88|fischl~.82','alyosha|qiqi~.95|nicole~.95|diona~.9|sucrose~.9'])
team('travcryo-f2p','{traveler-cryo} 全四星星輝','B',['星輝','平民'],
  ['traveler-cryo','beidou@6|beidou~.85','fischl|yae~1|ororon~.9','alyosha|qiqi~.95|nicole~.95|diona~.95|sucrose~.9'])
team('wrio-sc','{wriothesley} 星輝超導','A',['星輝','超導'],
  ['wriothesley|sandrone~1|cyno~.92|lohen~.9','traveler-cryo|odette~1','yae|mitya~1','nicole|beidou@6~.92|diona@6~.9|alyosha~.88'])
team('cyno-sc','{cyno} 星輝超導','B',['星輝','超導'],
  ['cyno','yae|mitya~.95','odette|traveler-cryo~.85','qiqi|alyosha~.95|escoffier~.95'])
team('mizuki-ssw','{mizuki} 星輝擴散','B',['星輝','擴散'],
  ['mizuki','faruzan@6|faruzan~.85|sucrose~.85','odette','traveler-cryo|vodyanitsa~1'])

# ======== 月曜（Lunar） ========
team('nefer-lb','{nefer} 月綻放','S',['月綻放','月兆'],
  ['nefer','lauma','columbina|aino~.9|kokomi~.85|furina~.85|xingqiu~.82','nahida|nilou~.95|baizhu~.92|zhongli~.88|sucrose~.88'],
  note='隊友先放技能，{nefer} E→E→Q 打 6 發特殊重擊；{lauma}幾乎不可替代。', gw='BEST')
team('nefer-aino','{nefer}＋{aino} 月綻放','A',['月綻放','月兆'],
  ['nefer','lauma','aino','zhongli|baizhu~.98|#shield~.85'], sus=3, flex='nahida~1|sucrose~.9')
team('flins-lc','{flins} 月感電','S',['月感電','月兆'],
  ['flins','ineffa|fischl~.85|shinobu~.8','columbina|aino~.9|yelan~.85|mona~.85','sucrose|jahoda~.95|xilonen~.92|kazuha~.88|durin~.85'],
  note='{flins}特殊 E → 6 秒內短 Q，重複兩次。需要兩名以上月兆角色達成「昇揚」。', gw='BEST')
team('flins-jahoda','{flins}＋{jahoda} 月感電','A',['月感電','月兆'],
  ['flins','ineffa|fischl~.92','columbina|mona~.9|aino~.9','jahoda'])
team('flins-f2p','{flins} 平民月感電','B',['月感電','平民'],
  ['flins','aino','lanyan|sucrose~.95|lynette~.9','fischl|shinobu~.95|ororon~.9'])
team('ineffa-neuv','{neuvillette}＋{ineffa} 月感電','A',['月感電','重擊'],
  ['neuvillette','ineffa','furina','kazuha|columbina~1|sucrose~.9|xilonen~.95'])
team('ineffa-lc','{ineffa} 月感電','A',['月感電','月兆'],
  ['clorinde|sethos~.85|mizuki~.85','ineffa','columbina|aino~.9','sucrose|yae~.9|jahoda~.92'])
team('ineffa-f2p','{ineffa} 平民月感電','B',['月感電','平民'],
  ['ineffa','aino|xingqiu~.9','ororon|fischl~1','ifa|heizou~.95|sucrose~1|jahoda~1'])
team('freminet-lc','{freminet} 月感電','B',['月感電'],
  ['freminet','mika','furina','ineffa'])
team('ifa-ec','{ifa} 感電擴散','B',['感電','擴散'],
  ['ifa','ororon','fischl|ineffa~1','xingqiu|aino~.95'])
team('navia-lcr','{navia} 月結晶','A',['月結晶','岩'],
  ['navia','linnea','illuga@6|furina~.95|illuga~.9','columbina'])
team('chiori-lcr','{chiori}＋{navia} 月結晶','A',['月結晶','岩'],
  ['chiori','navia|noelle~.9','columbina','ineffa|illuga~1'])
team('itto-lcr','{itto} 月結晶','A',['月結晶','岩'],
  ['itto|noelle~.9|ningguang~.85','linnea','illuga@6|furina~.95|illuga~.9|gorou~.85','columbina'])
team('zibai-gorou','{zibai} 月結晶（抗打斷）','A',['月結晶'],
  ['zibai','gorou|zhongli~1','linnea|illuga~.95','columbina'])
team('columbina-lb','{columbina} 站場月綻放','A',['月綻放','月兆'],
  ['columbina','lauma','nilou|xingqiu~.85|aino~.85','baizhu|nahida~.95|yaoyao~.85'])

# ======== 魔女會（Hexerei） ========
team('varka-pyro','{varka} 雙火魔女隊','S',['魔女會','擴散'],
  ['varka','prune|venti~.92','nicole|bennett~.88','durin|bennett~.9|xiangling~.82'],
  note='{varka}傷害依隊友元素轉換（火＞水＞雷＞冰），雙火最強；大招基本不放。', gw='POP')
team('lohen-melt','{lohen} 魔女會融化','S',['融化','魔女會'],
  ['lohen','durin','nicole|bennett~.88','prune|xilonen~1|citlali~1|sucrose~.85'],
  note='隊友先放技能，{lohen}長時間站場打 N1C，穿插特殊 E。', gw='RX')
team('lohen-freeze','{lohen} 凍結','B',['凍結'],
  ['lohen','escoffier','mona|furina~1','vodyanitsa'])
team('kinich-burn','{kinich} 魔女會燃燒','A',['燃燒','魔女會'],
  ['kinich','emilie','nicole|bennett~.92|iansan~.9','durin|mavuika~1'], gw='RX')
team('venti-pyro','{venti} 魔女會','A',['魔女會','擴散'],
  ['venti','faruzan|prune~1','durin','nicole|bennett~.9'])
team('wanderer-hex','{wanderer} 魔女會','A',['魔女會','風'],
  ['wanderer','faruzan','durin','nicole|bennett~.9'])
team('chasca-hex','{chasca} 魔女會','A',['魔女會'],
  ['chasca','iansan|ororon~.95','durin','nicole|bennett~.9'])
team('navia-hex','{navia} 魔女會','A',['魔女會','岩'],
  ['navia','xilonen|albedo~.95','durin','nicole|bennett~.95'])
team('mona-hex','{mona} 魔女會','B',['魔女會'],
  ['mona','durin','nicole','xilonen'])
team('lyney-hex','{lyney} 魔女會超載','A',['超載','魔女會'],
  ['lyney|yoimiya~.92|arlecchino~1|klee~.9|yanfei~.85','nicole','chevreuse','fischl'])
team('lyney-durin','{lyney} 魔女會','A',['魔女會'],
  ['lyney','nicole','durin','emilie|bennett~.9'])
team('razor-hex','{razor} 魔女會超載','B',['超載','魔女會','平民'],
  ['razor|klee~1','durin','prune|chevreuse~.9','nicole|bennett~.9'], gw='RX')
team('itto-hex','{itto} 魔女會','B',['魔女會','岩'],
  ['itto|noelle~.9','albedo','durin','gorou'])
team('wrio-melt','{wriothesley} 魔女會融化','A',['融化','魔女會'],
  ['wriothesley','xilonen','durin','nicole'])
team('durin-overload','{durin} 超載','A',['超載'],
  ['raiden|clorinde~1|sethos~.85|cyno~.9|keqing~.9','fischl','durin','chevreuse'])

# ======== 那維萊特／水 ========
team('neuv-hyper','{neuvillette} 重擊 Hypercarry','S',['水','重擊'],
  ['neuvillette','furina|vodyanitsa~.92','kazuha|baizhu~.88|sucrose~.85|venti~.85','xilonen|lanyan~.9|charlotte~.85|baizhu~.88|kokomi~.85|zhongli~.85|#healer~.75|#shield~.75'],
  note='{neuvillette}重擊站場，{furina}增傷，風擴散減抗。', sus=3, flex='fischl~.92|columbina~.95|yelan~.9|nahida~.88')
team('neuv-freeze','{neuvillette} 凍結','S',['凍結','重擊'],
  ['neuvillette','furina','escoffier','vodyanitsa|citlali~.95'])
team('neuv-nahida','{neuvillette} 超綻放','A',['超綻放','重擊'],
  ['neuvillette','nahida','raiden|shinobu~1|fischl~.95','zhongli|baizhu~1|#shield~.85'], sus=3, flex='furina~1|kazuha~.95')
team('mono-hydro','{kokomi} 純水','A',['水'],
  ['kokomi','furina','yelan|xingqiu~.92','kazuha|sucrose~.9'])
team('sigewinne','{sigewinne} 水系','B',['水'],
  ['sigewinne','ayato|neuvillette~1','xingqiu|kazuha~.95','furina'])
team('sigewinne-geo','{sigewinne} 岩水','B',['水','岩'],
  ['sigewinne','furina','navia','chiori|zhongli~.95'])

# ======== 冰 ========
team('skirk-freeze','{skirk} 純凍','S',['冰','凍結'],
  ['skirk','escoffier','furina|yelan~.95|xingqiu~.88|mona~.88','shenhe|yelan~1|vodyanitsa~1|citlali~.92|candace~.85|mona~.85|charlotte~.85|layla@4~.85|chongyun@2~.82|dahlia~.85'],
  note='隊上只放冰、水角色以發揮{skirk}天賦；{escoffier}是核心輔助。', gw='POP')
team('skirk-easy','{skirk} 平民水冰','B',['冰','平民'],
  ['skirk','xingqiu|barbara~.92','layla','candace'])
team('ayaka-freeze','{ayaka} 凍結','A',['凍結'],
  ['ayaka','escoffier|shenhe~.95','furina|kokomi~.92','vodyanitsa|kazuha~1|rosaria~.85'])
team('ayaka-f2p','{ayaka} 平民凍結','B',['凍結','平民'],
  ['ayaka','rosaria|diona~.95','kokomi|xingqiu~.9|barbara~.85','kazuha|sucrose~.92|venti~1'])
team('ayato-freeze','{ayato} 凍結','B',['凍結'],
  ['ayato','furina','vodyanitsa','escoffier'])
team('ganyu-freeze','{ganyu} 凍結','B',['凍結'],
  ['ganyu','citlali','escoffier','furina'])
team('aloy-freeze','{aloy} 凍結','C',['凍結'],
  ['aloy','escoffier','furina','yelan'])
team('freminet-shatter','{freminet} 碎冰','B',['碎冰','物理'],
  ['freminet','shenhe','escoffier','furina'])
team('furina-freeze','{furina} 凍結','B',['凍結'],
  ['furina','ayaka','shenhe','escoffier'])

# ======== 蒸發 ========
team('mualani-vape','{mualani} 蒸發','A',['蒸發'],
  ['mualani','mavuika|xiangling~.88','xilonen|candace~.9','kazuha|sucrose~.9|xilonen~.95'], gw='RX')
team('arle-vape','{arlecchino} 逆蒸發','S',['蒸發'],
  ['arlecchino|mavuika~.95|hutao~.95|klee~.85','yelan|xingqiu~.92|furina~.92','bennett','yunjin|xilonen~1|kazuha~1|lanyan~.95'], gw='RX')
team('arle-melt','{arlecchino} 融化','S',['融化'],
  ['arlecchino','citlali|layla~.85|kaeya~.82','xilonen|kazuha~.95|lanyan~.9','bennett'])
team('hutao-vape','{hutao} 蒸發','S',['蒸發'],
  ['hutao','furina','yelan|xingqiu~.92','xilonen|xianyun~.95|zhongli~.9|layla~.85'], sus=3, flex='kazuha~.9|citlali~.92|amber~.8')
team('hutao-double','{hutao} 雙水蒸發','A',['蒸發'],
  ['hutao','xingqiu','yelan','zhongli|xilonen~1|layla~.88|#shield~.8'], sus=3, flex='kazuha~.9|amber~.85')
team('gaming-vape','{gaming} 下落蒸發','B',['蒸發','下落'],
  ['gaming','xianyun|jean~.85','furina|xingqiu~.9|yelan~.92','bennett'])
team('gaming-melt','{gaming} 融化','B',['融化'],
  ['gaming','citlali|rosaria~.85','sucrose|iansan~.92','bennett'])
team('yoimiya-vape','{yoimiya} 蒸發','A',['蒸發'],
  ['yoimiya','yelan|xingqiu~.92','citlali|yunjin~.92','bennett'])
team('yoimiya-geo','{yoimiya} 岩蒸發','B',['蒸發','岩'],
  ['yoimiya','yelan|xingqiu~.92','yunjin|bennett~1','zhongli|xilonen~1'], sus=3, flex='kazuha~.9')
team('diluc-vape','{diluc} 蒸發','B',['蒸發'],
  ['diluc','xianyun|kazuha~.95|sucrose~.9','citlali|xingqiu~.95|yelan~.95','bennett'])
team('yanfei-vape','{yanfei} 蒸發','C',['蒸發'],
  ['yanfei','furina|xingqiu~.95','yelan|xingqiu~.95','bennett'])
team('childe-national','{childe} 國家隊','A',['國家隊'],
  ['childe','kazuha|sucrose~.88','xiangling','bennett'])
team('chasca-swirl','{chasca} 下落轉化','A',['擴散'],
  ['chasca','ororon|fischl~.85','furina|citlali~.95|xilonen~.95','bennett|mavuika~1|xiangling~.85'], gw='RX')
team('dehya-burn','{dehya} 燃燒','B',['燃燒'],
  ['dehya','wriothesley|nahida~1','emilie','bennett'])

# ======== 融化 ========
team('wrio-revmelt','{wriothesley} 逆融化','A',['融化'],
  ['wriothesley|ganyu~.95|hutao~1','thoma|xiangling~1|traveler-pyro~.9|citlali~.95','bennett','kazuha|sucrose~.9'], gw='RX')
team('ganyu-melt','{ganyu} 融化','B',['融化'],
  ['ganyu','mavuika|xiangling~.9','bennett','xilonen|zhongli~.9'])
team('shenhe-melt','{wriothesley} 融化','B',['融化'],
  ['wriothesley','shenhe','xiangling','bennett'])
team('aloy-melt','{aloy} 融化','C',['融化'],
  ['aloy','rosaria','xiangling','bennett'])
team('kaeya-melt','{kaeya} 四星融化','C',['融化','平民'],
  ['kaeya|chongyun~1','rosaria','xiangling','bennett'])
team('lyney-pyro','{lyney} 純火','A',['火'],
  ['lyney','durin|bennett~.9','bennett|chevreuse~.9','zhongli|kazuha~1|xilonen~1'], sus=3, flex='kazuha~1|xilonen~1')

# ======== 超載／雷 ========
team('varesa-overload','{varesa} 超載','A',['超載','下落'],
  ['varesa','chevreuse','iansan','mavuika|durin~.95'], gw='RX')
team('varesa-plunge','{varesa} 下落','A',['下落','雷'],
  ['varesa','iansan','furina','xianyun'])
team('travpyro-overload','{traveler-pyro} 超載','B',['超載'],
  ['traveler-pyro','varesa','iansan','chevreuse'])
team('clorinde-overload','{clorinde} 超載','A',['超載'],
  ['clorinde','fischl','chevreuse','thoma|bennett~1|xiangling~.9|durin~.95'])
team('dehya-overload','{dehya}＋{lyney} 超載','B',['超載'],
  ['dehya','lyney','yae','chevreuse'])
team('raiden-sara','{raiden}＋{sara}','A',['超載','雷'],
  ['raiden','sara','chevreuse@6|chevreuse~.85','bennett'])
team('raiden-national','{raiden} 國家隊','S',['國家隊','平民友善'],
  ['raiden','xingqiu|yelan~.97','xiangling','bennett|jean~.85|lynette~.85'],
  note='{raiden}全隊回能，配{xiangling}、{xingqiu}、{bennett}經典打法。')
team('eula-phys','{eula} 超導','B',['超導','物理'],
  ['eula','raiden|dori~.9|traveler-electro~.85','bennett|zhongli~.95','mika@6|mika~.92|rosaria~.92'], gw='RX')
team('eula-f2p','{eula} 平民超導','C',['超導','平民'],
  ['eula','traveler-electro','bennett','diona'])

# ======== 燃燒／綻放／草 ========
team('travpyro-burn','{traveler-pyro} 燃燒','B',['燃燒'],
  ['traveler-pyro|chongyun~.9','kinich|emilie~1','emilie|xiangling~1','bennett'])
team('alhaitham-agg','{alhaitham} 激化','A',['激化'],
  ['alhaitham','fischl|yae~.95','shinobu|zhongli~.95','nahida'], gw='RX')
team('alhaitham-hyper','{alhaitham} 超綻放','A',['超綻放'],
  ['alhaitham','lauma|nahida~1','xingqiu|furina~.95','shinobu'])
team('cyno-quicken','{cyno} 激化','A',['激化'],
  ['cyno','fischl','nahida','baizhu|xilonen~.9'], gw='RX', sus=3, flex='furina~.9|kazuha~.88')
team('cyno-hyper','{cyno} 超綻放','B',['超綻放'],
  ['cyno','nahida','furina|xingqiu~.95','baizhu'])
team('tighnari-spread','{tighnari} 蔓激化','B',['激化'],
  ['tighnari','yae|fischl~.95','yaoyao|nahida~1','zhongli|nahida~.95|traveler-dendro@6~.85'], gw='RX')
team('keqing-agg','{keqing} 激化','A',['激化'],
  ['keqing','nahida','fischl','xilonen|kazuha~.95|shinobu~.9'])
team('lisa-quicken','{lisa} 激化','C',['激化'],
  ['lisa','nahida','baizhu','shinobu'])
team('dori-quicken','{dori} 激化','C',['激化','平民'],
  ['dori|sayu~1','shinobu','nahida','sayu|fischl~1'])
team('kirara-quicken','{kirara} 四星激化','C',['激化','平民'],
  ['kirara@6|kirara~.9','sucrose','fischl','beidou'])
team('nilou-superbloom','{nilou} 綻放','S',['綻放'],
  ['nilou','kokomi|kaveh~.88|barbara~.85|kirara~.85|columbina~.95','lauma|collei~.85|xingqiu~.85','nahida|yaoyao~.85|baizhu~.9|collei~.82|traveler-dendro~.82'],
  note='水草純綻放，豐穰之核傷害極高；隊上只能放水、草角色。', gw='RX')
team('nilou-bloom','{nilou} 平民綻放','A',['綻放','平民友善'],
  ['nilou','kokomi|yelan~1|barbara~.88|xingqiu~.88','nahida|traveler-dendro~.85','collei|traveler-dendro~1|yaoyao~1'])
team('ayato-burgeon','{ayato} 烈綻放','B',['烈綻放'],
  ['ayato','thoma','nahida','baizhu'])
team('razor-burgeon','{razor} 烈綻放','C',['烈綻放'],
  ['razor','lauma','xingqiu','bennett'])
team('nahida-hyperbloom','{nahida} 超綻放','A',['超綻放','平民友善'],
  ['nahida','xingqiu|furina~.95','shinobu|raiden~.92|fischl~.85','yelan|furina~1|kokomi~.85'])
team('kirara-hyper','{kirara} 超綻放','B',['超綻放'],
  ['kirara','nahida','xingqiu','shinobu'])
team('lisa-hyper','{lisa} 超綻放','C',['超綻放'],
  ['lisa','nahida','yelan','zhongli'])
team('hyperbloom-4','{collei} 四星超綻放','B',['超綻放','平民'],
  ['collei|yaoyao~1','sucrose|yelan~1','xingqiu','shinobu'])
team('dahlia-agg','{clorinde}＋{dahlia} 激化','B',['激化'],
  ['clorinde','dahlia','fischl','nahida'])

# ======== 感電 ========
team('ayato-ec','{ayato} 感電','B',['感電'],
  ['ayato','yae','fischl','sayu|kazuha~1'])
team('heizou-ec','{heizou} 感電擴散','B',['感電','擴散'],
  ['heizou','xingqiu','beidou','fischl'])
team('dori-ec','{dori} 感電擴散','C',['感電','擴散'],
  ['dori','sucrose','yelan|xingqiu~.95','beidou'])
team('beidou-ec','{beidou} 四星感電擴散','B',['感電','平民'],
  ['beidou','sucrose','xingqiu','ororon|fischl~1|ineffa~1'])

# ======== 岩 ========
team('itto-mono','{itto} 純岩','B',['岩'],
  ['itto','chiori|albedo~.95','gorou','zhongli'], sus=3, flex='illuga~.95|xilonen~1')
team('navia-geo','{navia} 結晶','A',['岩'],
  ['navia','furina|xingqiu~.88','xilonen|zhongli~.88|chiori~.9|illuga~.92','bennett|xiangling~.88|chevreuse~.88'])
team('noelle-geo','{noelle} 岩水','B',['岩'],
  ['noelle@1|noelle~.85','yunjin','furina','yelan'])
team('xinyan-geo','{xinyan} 火岩','C',['岩','火'],
  ['xinyan@6|xinyan~.85','gorou','albedo','bennett'])
team('klee-geo','{klee} 岩火','B',['火','岩'],
  ['klee','furina','albedo','xilonen'])
team('kachina-pyro','{kachina}＋{navia} 火岩','B',['岩'],
  ['kachina','navia','xiangling','bennett'])
team('kachina-hydro','{kachina} 岩水','C',['岩'],
  ['kachina','noelle','chiori','furina'])
team('gorou-geo','{gorou} 平民岩','C',['岩','平民'],
  ['noelle','gorou','yunjin','bennett'])

# ======== 風 ========
team('venti-hyper','{venti} 風系主C','B',['風'],
  ['venti','faruzan','bennett','durin'])
team('xiao-plunge','{xiao} 下落','B',['下落','風'],
  ['xiao','faruzan','furina|bennett~.95','xianyun|zhongli~.9'])
team('wanderer','{wanderer} 風系主C','B',['風'],
  ['wanderer','faruzan','bennett|yelan~.92','furina|yelan~.95|zhongli~.85'])

# ======== 平民／四星 ========
team('pure-national','純四星國家隊','A',['國家隊','平民'],
  ['xiangling','xingqiu','bennett','sucrose|chevreuse~.9|kazuha~1|traveler-anemo~.8|jean~.8'],
  note='最強的四星隊伍，{xiangling}鍋巴＋{xingqiu}雨簾＋{bennett}加攻。')
team('overload-f2p','{chevreuse} 超載','B',['超載','平民'],
  ['xiangling','chevreuse','fischl|beidou~.95|shinobu~.9|ororon~.9','bennett'])
team('freebies','{traveler-anemo} 配布角色隊','C',['平民'],
  ['traveler-anemo','lisa','barbara','xiangling'])
team('freebies-geo','{amber} 配布火岩','C',['平民','岩'],
  ['amber','noelle','traveler-geo','xiangling'])

# 新片語翻譯（隊名後綴／標籤）：繁中 → (日文, 英文)
NEW_PHRASES = {
  '後台星輝超導': ('裏星輝超電導', 'Off-field Stellar-Conduct'),
  '逆蒸發': ('逆蒸発', 'Reverse Vaporize'),
  '逆融化': ('逆溶解', 'Reverse Melt'),
  '魔女會融化': ('魔女会溶解', 'Hexerei Melt'),
  '魔女會燃燒': ('魔女会燃焼', 'Hexerei Burning'),
  '烈綻放': ('烈開花', 'Burgeon'),
  '碎冰': ('砕氷', 'Shatter'),
  '純水': ('純水', 'Mono Hydro'),
  '純火': ('純炎', 'Mono Pyro'),
  '火岩': ('炎岩', 'Pyro/Geo'),
  '岩火': ('岩炎', 'Geo/Pyro'),
  '岩水': ('岩水', 'Geo/Hydro'),
  '岩蒸發': ('岩蒸発', 'Geo Vaporize'),
  '感電擴散': ('感電拡散', 'Electro-Charged Swirl'),
  '四星感電擴散': ('星4感電拡散', 'All-4★ EC Swirl'),
  '四星融化': ('星4溶解', 'All-4★ Melt'),
  '四星超綻放': ('星4超開花', 'All-4★ Hyperbloom'),
  '四星激化': ('星4激化', 'All-4★ Aggravate'),
  '平民超導': ('無課金超電導', 'F2P Superconduct'),
  '平民水冰': ('無課金水氷', 'F2P Hydro/Cryo'),
  '平民岩': ('無課金岩', 'F2P Geo'),
  '配布角色隊': ('配布キャラ編成', 'Free Characters'),
  '配布火岩': ('配布炎岩', 'Free Pyro/Geo'),
  '下落蒸發': ('落下蒸発', 'Plunge Vaporize'),
  '月結晶（抗打斷）': ('月結晶（中断耐性）', 'Lunar-Crystallize (Poise)'),
  '火': ('炎', 'Pyro'),
}
