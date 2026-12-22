# 隊伍資料（以 GameWith 標準配隊為主，2026-12 / Ver.7.3）
# team(id, 隊名, 評級, 標籤, slots, **選項)
#   隊名：'{key} 片語'；選項：sus=生存位格子, flex=隊上已有人負責生存時可改放的角色, note=說明, gw=GameWith 分組
T = []
def team(id, name, tier, tags, slots, **kw): T.append(dict(id=id, name=name, tier=tier, tags=tags, slots=slots, **kw))

# ======== GameWith 現環境最強 4 隊 ========
team('anastasya-sc','{anastasya} 星超導','S',['星爍','超導'],
  ['anastasya','odette|sucrose~.85|qiqi~.82|diona~.82','yae|mitya~.95|alyosha~.88|beidou~.85|sucrose~.85','danica|vodyanitsa~.9|escoffier~.9|nicole~.88|alyosha~.85|diona~.85|qiqi~.85'],
  note='{anastasya}長按 E 進入攻擊型站場輸出；{danica}降冰雷抗、加攻並提供護盾。', gw='TOP4')
team('sandrone-sc','{sandrone} 星超導','S',['星爍','超導'],
  ['sandrone|wriothesley@2~.92|cyno@2~.88','odette|anastasya~1|traveler-cryo~.85|sucrose~.82','yae|mitya@1~1|mitya~.92|alyosha~.88|beidou~.85','danica|escoffier~.95|vodyanitsa~.92|nicole~.92|qiqi~.88|diona~.88|alyosha~.88'],
  note='{sandrone}站場重擊召喚光束，{odette}把超導轉為星爍反應，{yae}掛雷。', gw='POP')
team('danica-sc','{danica} 星超導主C','A',['星爍','超導'],
  ['danica','odette|anastasya~1','yae|mitya~.95|alyosha~.88|sucrose~.85','valeriy|nicole~.92|alyosha~.88|qiqi~.85|diona~.85'],
  note='{danica}攻擊型無法給盾（4 命前），由{valeriy}負責護盾。')
team('vesna-ssw','{vesna} 星擴散','S',['星爍','擴散'],
  ['vesna|mizuki@2~.88','anastasya|faruzan@6~.95|traveler-cryo~.9|diona~.85|qiqi~.85|sucrose~.85','odette|traveler-cryo~.88|faruzan~.85|sucrose~.82','vodyanitsa|diona~.85|qiqi~.85|traveler-cryo~.85'],
  note='{vesna}站場持續擴散冰元素觸發星爍，靠攻擊力縮放。', gw='TOP4')
team('vesna-f2p','{vesna} 平民星爍','B',['星爍','平民'],
  ['vesna','sucrose','traveler-cryo','diona'])
team('zibai-lcr','{zibai} 月結晶','S',['月結晶','月兆'],
  ['zibai','linnea|gorou~.88','illuga@6|illuga~.92|gorou~.88|ineffa~.88|zhongli~.88','columbina|aino~.85|xingqiu~.8|yelan~.8'],
  note='岩打在水上產生月結晶；沒有{columbina}輸出會明顯下降。', gw='TOP4')
team('mavuika-melt','{mavuika} 融化（夜魂）','S',['融化','夜魂'],
  ['mavuika','citlali|ganyu~.85|rosaria~.82|kaeya~.8','iansan|xilonen~1|kazuha~.92|bennett~.95','chevreuse|bennett~1|xilonen~.98|iansan~.95|durin~.92|xiangling~.85'],
  note='{citlali}掛冰並降抗，{xilonen}減抗加治療，{bennett}加攻。', gw='TOP4')
team('mavuika-overload','{mavuika} 超載','A',['超載'],
  ['mavuika','chevreuse@6|chevreuse~.85','ororon|fischl~.95','iansan|bennett~.92'])
team('mavuika-vape','{mavuika} 蒸發','A',['蒸發'],
  ['mavuika','furina|yelan~.9|mona~.88|xingqiu~.88','xilonen|citlali~.92|iansan~.9|kachina~.82','bennett|iansan~.92'])

# ======== 星爍（Stellar） ========
team('mitya-sc','{mitya} 星超導主C','A',['星爍','超導'],
  ['mitya','yae|alyosha~.9|beidou~.88|sucrose~.88','valeriy|sucrose~.88|diona~.88|qiqi~.88','odette|diona~.85|qiqi~.85|traveler-cryo~.85'],
  note='{mitya}長按 E 進入站場模式，以精通縮放，需要較高充能。')
team('sandrone-mitya','{sandrone}＋{mitya} 後台星超導','A',['星爍','超導'],
  ['sandrone|traveler-cryo~.85','mitya','odette|sucrose~.85|qiqi~.85|diona~.85','escoffier|vodyanitsa~.95|nicole~.92|qiqi~.88|diona~.88|alyosha~.88'])
team('mitya-f2p','{mitya} 平民星爍','B',['星爍','平民'],
  ['mitya','valeriy|fischl~.9|alyosha~.9|beidou~.9','diona|traveler-cryo~.95|qiqi~.95','sucrose'])
team('sandrone-f2p','{sandrone} 平民星爍','B',['星爍','平民'],
  ['sandrone','diona@6|diona~.88|traveler-cryo~.88|layla~.85','alyosha|valeriy~.92|beidou~.9|fischl~.85','sucrose|lynette~.9|valeriy~.9|layla~.88'])
team('sandrone-lc','{sandrone} 星爍月感電','A',['星爍','月感電'],
  ['sandrone','columbina|aino~.88','ineffa','xilonen|sucrose~.9'])
team('travcryo-ssw','{traveler-cryo} 星擴散','A',['星爍','擴散'],
  ['traveler-cryo','odette|alyosha~.85|qiqi~.85|nicole~.85|diona~.82|sucrose~.82|escoffier~.85|rosaria~.8','vesna|mizuki~.9|varka~.88|wanderer~.85|ifa~.82|heizou~.82|venti~.85','vodyanitsa|faruzan@6~.95|sucrose~.85|qiqi~.82|diona~.82|lanyan~.82'])
team('travcryo-sc','{traveler-cryo} 星超導','A',['星爍','超導'],
  ['traveler-cryo','odette|anastasya~1','yae|mitya~1|beidou@6~.88|fischl~.82','danica|alyosha~.92|qiqi~.9|nicole~.92|diona~.88|sucrose~.88'])
team('travcryo-f2p','{traveler-cryo} 全四星星爍','B',['星爍','平民'],
  ['traveler-cryo','beidou@6|beidou~.85','fischl|yae~1|ororon~.9','alyosha|qiqi~.95|nicole~.95|diona~.95|sucrose~.9'])
team('wrio-sc','{wriothesley} 星超導','A',['星爍','超導'],
  ['wriothesley|sandrone~1|cyno~.92|lohen~.9','odette|anastasya~1|traveler-cryo~.88','yae|mitya~1|beidou@6~.9|fischl~.85','danica|nicole~.95|escoffier~.92|zhongli~.9|beidou@6~.9|diona@6~.88|alyosha~.88'])
team('cyno-sc','{cyno} 星超導','A',['星爍','超導'],
  ['cyno','yae|mitya~.95|alyosha~.88|beidou~.85','odette|anastasya~1|traveler-cryo~.85','danica|valeriy~.95|nicole~.95|qiqi~.88|diona~.88|alyosha~.88'])
team('mizuki-ssw','{mizuki} 星擴散','B',['星爍','擴散'],
  ['mizuki','faruzan@6|faruzan~.85|sucrose~.85','odette|qiqi~.82|diona~.82','traveler-cryo|vodyanitsa~1|qiqi~.85|diona~.85'])
team('mizuki-lc','{mizuki} 月感電','A',['月感電','月兆'],
  ['mizuki','yae|ororon~.9|fischl~.88|aino~.88','ineffa','columbina|aino~.9|furina~.88|kokomi~.85'])
team('mizuki-melt','{mizuki} 融化','B',['融化','平民'],
  ['mizuki','kaeya|rosaria~1','xiangling','bennett|diona~.85'])

# ======== 月曜（Lunar） ========
team('nefer-lb','{nefer} 月綻放','S',['月綻放','月兆'],
  ['nefer','lauma|nahida~.85','columbina|aino~.9','zhongli|valeriy~.9|ineffa~.9|diona~.88|shinobu~.88|#shield~.8'],
  note='隊友先放技能，{nefer} E→E→Q 打 6 發特殊重擊；{lauma}幾乎不可替代。', gw='BEST', sus=3, flex='nahida~1|sucrose~.95')
team('nefer-nilou','{nefer}＋{nilou} 月綻放','A',['月綻放','月兆'],
  ['nefer','lauma','columbina|aino~.9','nilou|nahida~.92|sucrose~.88'])
team('nefer-f2p','{nefer} 平民月綻放','B',['月綻放','平民'],
  ['nefer','traveler-dendro|collei~.95','aino','shinobu|sucrose~.92|valeriy~.92|diona~.9|barbara~.88'])
team('flins-lc','{flins} 月感電','S',['月感電','月兆'],
  ['flins','ineffa|fischl~.85|beidou~.82|ororon~.82','columbina|aino~.9','sucrose|iansan~.95|jahoda~.95|xilonen~.92|bennett~.9'],
  note='{flins}特殊 E → 6 秒內短 Q，重複兩次。需要兩名以上月兆角色達成「昇揚」。', gw='BEST')
team('flins-jahoda','{flins}＋{jahoda} 月感電','A',['月感電','月兆'],
  ['flins','ineffa|fischl~.92','columbina|mona~.9|aino~.9','jahoda'])
team('flins-f2p','{flins} 平民月感電','B',['月感電','平民'],
  ['flins','fischl|iansan~.92|shinobu~.88|ororon~.88','aino','lanyan|sucrose~.95|jahoda~.95|bennett~.9'])
team('ineffa-neuv','{neuvillette}＋{ineffa} 月感電','S',['月感電','重擊'],
  ['neuvillette','columbina|furina~.95|aino~.88','ineffa|fischl~.85','xilonen|kazuha~.95|sucrose~.92|zhongli~.9'])
team('ineffa-lc','{ineffa} 月感電','A',['月感電','月兆'],
  ['clorinde|raiden~.97|keqing~.92|cyno~.92|sethos~.85|mizuki~.85','ineffa','columbina|aino~.9|yelan~.85|xingqiu~.82','sucrose|kazuha~1|xilonen~.95|jahoda~.92|yae~.88'])
team('ineffa-f2p','{ineffa} 平民月感電','B',['月感電','平民'],
  ['ineffa','ifa|mizuki~.95|sucrose~.9|heizou~.88','xingqiu|aino~.95','ororon|fischl~1|beidou~.9'])
team('freminet-lc','{freminet} 月感電','B',['月感電'],
  ['freminet','mika|escoffier~.92','furina|xingqiu~.88|yelan~.9','ineffa|fischl~.88|beidou~.85'])
team('ifa-ec','{ifa} 感電擴散','B',['感電','擴散'],
  ['ifa','ororon','fischl|ineffa~1','xingqiu|aino~.95'])
team('navia-lcr','{navia} 月結晶','A',['月結晶','岩'],
  ['navia','linnea|zhongli~.88|ineffa~.88','illuga@6|furina~.95|illuga~.9|ineffa~.88|zhongli~.85','columbina|aino~.85|furina~.82|xingqiu~.8'])
team('chiori-lcr','{chiori}＋{navia} 月結晶','A',['月結晶','岩'],
  ['chiori','navia|itto~.92|ningguang~.85','columbina','ineffa|aino~.88|fischl~.85'])
team('chiori-noelle','{chiori}＋{noelle} 月結晶','B',['月結晶','岩'],
  ['chiori','noelle|itto~1|ningguang~.9','illuga|aino~.88|ineffa~.88','columbina'])
team('itto-lcr','{itto} 月結晶','A',['月結晶','岩'],
  ['itto|noelle~.9|ningguang~.85','linnea|gorou~.88|chiori~.88','illuga@6|furina~.95|illuga~.9|chiori~.88|zhongli~.85','columbina'])
team('zibai-easy','{zibai} 平民月結晶','B',['月結晶','平民'],
  ['zibai','illuga|gorou~.9','aino|xingqiu~.88','dahlia|gorou~.9|noelle~.88'])
team('columbina-lb','{columbina} 站場月綻放','A',['月綻放','月兆'],
  ['columbina','nilou|nahida~.88','lauma|nahida~.9','baizhu|shinobu~.88'])

# ======== 魔女會（Hexerei） ========
team('varka-pyro','{varka} 雙火魔女隊','S',['魔女會','擴散'],
  ['varka','prune|venti~.92|kazuha~.88|sucrose~.85','durin|mavuika~.92|xiangling~.85','nicole|bennett~.88'],
  note='{varka}傷害依隊友元素轉換（火＞水＞雷＞冰），雙火最強；大招基本不放。', gw='POP')
team('varka-hydro','{varka} 水系','A',['魔女會','擴散'],
  ['varka','prune|venti~.92|sucrose~.85|jean~.85','mona|furina~.95|yelan~.92|xingqiu~.88|candace~.85','vodyanitsa|dahlia~.92|sigewinne~.9|kokomi~.88'])
team('varka-cryo','{varka} 冰系','B',['魔女會','擴散'],
  ['varka','prune|venti~.92|sucrose~.85','odette|shenhe~.88|traveler-cryo~.88|lohen~.85','escoffier|qiqi~.85|diona~.85|charlotte~.85'])
team('varka-electro','{varka} 雷系','B',['魔女會','擴散'],
  ['varka','prune|venti~.92|sucrose~.85','fischl|iansan~.92|yae~.92|ineffa~.92','valeriy|iansan~.9|alyosha~.88|shinobu~.85'])
team('lohen-melt','{lohen} 魔女會融化','S',['融化','魔女會'],
  ['lohen','xilonen|citlali~1|prune~.92|sucrose~.88|mona~.85','durin|mavuika~.9|xiangling~.85','nicole|bennett~.88'],
  note='隊友先放技能，{lohen}長時間站場打 N1C，穿插特殊 E。', gw='RX')
team('lohen-burn','{lohen} 燃燒融化','A',['燃燒','融化'],
  ['lohen','emilie|nahida~.9','durin|mavuika~.92|xiangling~.85','nicole|bennett~.9'])
team('lohen-freeze','{lohen} 凍結','A',['凍結'],
  ['lohen','escoffier','mona','vodyanitsa|furina~.95|yelan~.9|xingqiu~.88'])
team('kinich-burn','{kinich} 魔女會燃燒','A',['燃燒','魔女會'],
  ['kinich','emilie|iansan~.85','durin|mavuika~1|xiangling~.88','nicole|bennett~.92|iansan~.9|thoma~.85'], gw='RX')
team('kinich-vape','{kinich} 燃燒蒸發','A',['燃燒','蒸發'],
  ['kinich','furina','xiangling|mavuika~1|dehya~.88|thoma~.85','bennett|sigewinne~.9|baizhu~.9|yaoyao~.85'])
team('venti-pyro','{venti} 魔女會','A',['魔女會','擴散'],
  ['venti','faruzan|prune~1|mona~.88','durin|mavuika~.95|fischl~.85|xingqiu~.85','nicole|bennett~.9'])
team('wanderer-hex','{wanderer} 魔女會','A',['魔女會','風'],
  ['wanderer','faruzan|prune~.95|venti~.9|mona~.85','durin|fischl~.85|yelan~.85|xingqiu~.85','nicole|bennett~.9'])
team('wanderer-ssw','{wanderer} 星擴散','A',['星爍','擴散'],
  ['wanderer','faruzan','odette|traveler-cryo~.88','vodyanitsa|diona~.85|qiqi~.85|nicole~.85'])
team('wanderer-lc','{wanderer} 月感電','A',['月感電','風'],
  ['wanderer','faruzan|sucrose~.88|linnea~.85','columbina|aino~.85|yelan~.85|xingqiu~.82','ineffa'])
team('chasca-melt','{chasca} 融化','A',['融化'],
  ['chasca','citlali|shenhe~.9|escoffier~.9|kaeya~.8','mavuika|furina~.9|xiangling~.88','bennett|nicole~.9'])
team('chasca-hex','{chasca} 魔女會','A',['魔女會','超載'],
  ['chasca','iansan|mona~.9|citlali~.9|fischl~.88','durin|mavuika~.95|xiangling~.88','nicole|bennett~.92'])
team('navia-hex','{navia} 魔女會','A',['魔女會','岩'],
  ['navia','xilonen|albedo~.92|zhongli~.9|ayato~.88','durin|mavuika~.95|xiangling~.88','nicole|bennett~.92'])
team('mona-hex','{mona} 魔女會','B',['魔女會'],
  ['mona','durin','nicole','xilonen'])
team('lyney-hex','{lyney} 魔女會超載','A',['超載','魔女會'],
  ['lyney|arlecchino~1|yoimiya~.92|klee~.9|yanfei~.85','chevreuse|durin~.92|bennett~.92','nicole|durin~.95','fischl|yae~.92|raiden~.9|beidou~.88'])
team('lyney-durin','{lyney} 燃燒','A',['燃燒','魔女會'],
  ['lyney|arlecchino~1|yoimiya~.95','durin|mavuika~.95|xiangling~.9|dehya~.88','nicole|bennett~.92','emilie'])
team('razor-hex','{razor} 魔女會超載','B',['超載','魔女會','平民'],
  ['razor','durin','chevreuse|fischl~.9','bennett|fischl~.9'], gw='RX')
team('razor-lc','{razor} 月感電','B',['月感電'],
  ['razor','ineffa','columbina|aino~.9|xingqiu~.85|yelan~.85','sucrose|fischl~.85|mona~.82'])
team('itto-hex','{itto} 魔女會','B',['魔女會','岩'],
  ['itto|noelle~.9','albedo','durin|mona~.85','gorou@4|gorou~.9|zhongli~.92|bennett~.88'])
team('itto-hydro','{itto} 岩水','B',['岩','水'],
  ['itto','xilonen|chiori~.92|zhongli~.9|kachina~.85','furina','sigewinne|escoffier~.9|charlotte~.88|barbara~.85'])
team('wrio-melt','{wriothesley} 魔女會融化','A',['融化','魔女會'],
  ['wriothesley','xilonen|citlali~.92|prune~.92|sucrose~.88','durin|xiangling~.88','nicole|bennett~.92'])
team('wrio-burnmelt','{wriothesley} 燃燒融化','A',['燃燒','融化'],
  ['wriothesley|ganyu~.9|rosaria~.8|chongyun~.8','emilie|nahida~.9','durin|mavuika~.95|xiangling~.88|thoma~.85','nicole|bennett~.92'])
team('wrio-freeze','{wriothesley} 凍結','A',['凍結'],
  ['wriothesley','escoffier|charlotte~.85|jean~.85','furina|mona~.9|kokomi~.9','yelan|xingqiu~.9|shenhe~.9'])
team('durin-overload','{durin} 超載','A',['超載'],
  ['raiden|keqing~.92|cyno~.9|sethos~.85','durin|xiangling~.88','chevreuse@6|chevreuse~.9|bennett~.9','nicole|fischl~.92|bennett~.9'])

# ======== 那維萊特／水 ========
team('neuv-hyper','{neuvillette} 重擊 Hypercarry','S',['水','重擊'],
  ['neuvillette','furina|mavuika~.88|mona~.88|fischl~.85','kazuha|citlali~.92|ororon~.85|lanyan~.85|sucrose~.85','xilonen|citlali~.95|zhongli~.9|baizhu~.9|lanyan~.88|charlotte~.85|kokomi~.85|#healer~.75|#shield~.75'],
  note='{neuvillette}重擊站場，{furina}增傷，風擴散減抗。', sus=3, flex='fischl~.92|columbina~.95|yelan~.9|nahida~.88')
team('neuv-freeze','{neuvillette} 凍結','S',['凍結','重擊'],
  ['neuvillette','furina|mona~.9|citlali~.88','escoffier|citlali~.9','vodyanitsa|citlali~.95|mona~.9|xilonen~.9|kazuha~.9'])
team('neuv-nahida','{neuvillette} 超綻放','A',['超綻放','重擊'],
  ['neuvillette','nahida|traveler-dendro~.85|collei~.85','raiden|shinobu~.95|fischl~.9|yae~.9','zhongli|lanyan~.95|baizhu~.95|layla~.9|#shield~.85'], sus=3, flex='furina~1|kazuha~.95')
team('neuv-lauma','{neuvillette}＋{lauma} 超綻放','A',['超綻放','月兆'],
  ['neuvillette','lauma','furina|mona~.88|citlali~.85','ineffa|raiden~.92|shinobu~.9'])
team('kokomi-freeze','{kokomi} 凍結','B',['凍結','水'],
  ['kokomi','furina|mona~.9|xingqiu~.85','yelan|xingqiu~.9|citlali~.9','escoffier|citlali~.9|kazuha~.85|xilonen~.85'])
team('sigewinne','{sigewinne} 水系','B',['水'],
  ['mualani|ayato~.9|childe~.88|kokomi~.85','sigewinne','kazuha|xilonen~.9|zhongli~.88|kachina~.82','furina'])
team('sigewinne-geo','{sigewinne} 岩水','B',['水','岩'],
  ['navia|ningguang~.85|noelle~.85','sigewinne','furina|yelan~.92|xingqiu~.88','xilonen|chiori~.92|albedo~.9|zhongli~.9'])

# ======== 冰 ========
team('skirk-freeze','{skirk} 純凍','S',['冰','凍結'],
  ['skirk','escoffier|shenhe~.88|mika~.85|charlotte~.85','furina|mona~.9','vodyanitsa|dahlia~.97|mona~.92|shenhe~.92|yelan~.9'],
  note='隊上只放冰、水角色以發揮{skirk}天賦；{escoffier}是核心輔助。', gw='POP')
team('skirk-burst','{skirk} 元素爆發凍結','A',['冰','凍結'],
  ['skirk','escoffier|charlotte~.85|mika~.85|sigewinne~.85','furina|shenhe~.9','mona|shenhe~.92|kokomi~.9'])
team('skirk-easy','{skirk} 平民水冰','B',['冰','平民'],
  ['skirk','layla|mika~.92|charlotte~.92','candace|dahlia~.95|rosaria~.9|kaeya~.88','xingqiu|barbara~.92'])
team('ayaka-freeze','{ayaka} 凍結','A',['凍結'],
  ['ayaka','escoffier|charlotte~.85|mika~.85|jean~.85','furina|mona~.9','vodyanitsa|mona~.9|shenhe~.9'])
team('ayaka-group','{ayaka} 聚怪凍結','B',['凍結'],
  ['ayaka|wriothesley~.9|ganyu~.9','shenhe|rosaria~.85|ganyu~.88','kazuha|venti~.95|sucrose~.88|xilonen~.85','kokomi|mona~.88'])
team('ayaka-f2p','{ayaka} 平民凍結','B',['凍結','平民'],
  ['ayaka','rosaria|diona~.95','kokomi|xingqiu~.9|barbara~.85','kazuha|sucrose~.92|venti~1'])
team('ayato-freeze','{ayato} 凍結','A',['凍結'],
  ['ayato','furina|mona~.9','escoffier|jean~.85|xilonen~.88','vodyanitsa|yelan~.92|citlali~.92|xingqiu~.88'])
team('ayato-hex','{ayato} 魔女會','B',['魔女會','蒸發'],
  ['ayato','xilonen|citlali~.92|sucrose~.88|mona~.85','durin|xiangling~.88','nicole|bennett~.92|mona~.85'])
team('ganyu-freeze','{ganyu} 凍結','A',['凍結'],
  ['ganyu','citlali|shenhe~.92','escoffier|charlotte~.85|jean~.85','furina|mona~.9|kokomi~.9'])
team('aloy-freeze','{aloy} 凍結','C',['凍結'],
  ['aloy','escoffier','furina','yelan'])
team('freminet-shatter','{freminet} 碎冰','B',['碎冰','物理'],
  ['freminet','shenhe','escoffier|jean~.85|charlotte~.85','furina|mona~.88|kokomi~.88'])
team('furina-freeze','{furina} 凍結','B',['凍結'],
  ['furina','ayaka','shenhe','escoffier'])

# ======== 蒸發 ========
team('mualani-vape','{mualani} 蒸發','A',['蒸發'],
  ['mualani','mona|xilonen~.95|candace~.88','mavuika|durin~.92|xiangling~.88','sucrose|kazuha~1|citlali~.95|albedo~.88'], gw='RX', noSustainOk=True)
team('mualani-durin','{mualani}＋{durin} 蒸發','A',['蒸發'],
  ['mualani','durin','albedo|mona~.9','xilonen|kazuha~.9|sucrose~.88'])
team('arle-vape','{arlecchino} 逆蒸發','A',['蒸發'],
  ['arlecchino|mavuika~.95|hutao~.95|klee~.85','yelan|xingqiu~.92','zhongli|xilonen~1|lanyan~.92|yunjin~.9','bennett|yunjin~.88|thoma~.85'], gw='RX')
team('arle-melt','{arlecchino} 融化','S',['融化'],
  ['arlecchino','citlali|escoffier~.9|rosaria~.85|kaeya~.82','xilonen|kazuha~.92|lanyan~.9|zhongli~.88','bennett'])
team('hutao-vape','{hutao} 蒸發','S',['蒸發'],
  ['hutao','furina|mona~.85|xingqiu~.88','yelan|xingqiu~.92','xilonen|zhongli~.92|jean~.88|bennett~.88'], sus=3, flex='kazuha~.9|citlali~.92|amber~.8')
team('hutao-double','{hutao} 雙水蒸發','A',['蒸發'],
  ['hutao','yelan|mona~.85|furina~.92','xingqiu|mona~.85|furina~.92','zhongli|xilonen~1|diona~.85|kirara~.85|layla~.85|#shield~.8'], sus=3, flex='kazuha~.9|amber~.85')
team('hutao-plunge','{hutao} 下落蒸發','A',['蒸發','下落'],
  ['hutao','yelan|xingqiu~.92','furina','xianyun|jean~.85'])
team('gaming-vape','{gaming} 下落蒸發','B',['蒸發','下落'],
  ['gaming|diluc~.92|klee~.9|hutao~.92','xianyun|jean~.85','furina','bennett|yelan~.92|xingqiu~.9'])
team('gaming-melt','{gaming} 融化','B',['融化'],
  ['gaming','citlali|escoffier~.9|rosaria~.85','sucrose|xianyun~1|xilonen~1|iansan~.95','bennett|iansan~.9'])
team('yoimiya-vape','{yoimiya} 蒸發','A',['蒸發'],
  ['yoimiya','yelan|xingqiu~.92','citlali|xilonen~.95|kazuha~.92|zhongli~.88','bennett|yunjin~.88|xilonen~.9'])
team('yoimiya-melt','{yoimiya} 融化','B',['融化'],
  ['yoimiya','citlali|xilonen~.9|kazuha~.9|zhongli~.85','escoffier|xingqiu~.8','bennett|yunjin~.88|xilonen~.9'])
team('yoimiya-geo','{yoimiya} 岩蒸發','B',['蒸發','岩'],
  ['yoimiya','yelan|xingqiu~.92','yunjin|bennett~1','zhongli|xilonen~1'], sus=3, flex='kazuha~.9')
team('diluc-melt','{diluc} 下落融化','A',['融化','下落'],
  ['diluc','xianyun','citlali|escoffier~.9|rosaria~.85','bennett'])
team('diluc-vape','{diluc} 下落蒸發','B',['蒸發','下落'],
  ['diluc','xianyun','furina|yelan~.92|xingqiu~.9','bennett'])
team('yanfei-vape','{yanfei} 蒸發','C',['蒸發'],
  ['yanfei','furina|xingqiu~.95','yelan|xingqiu~.95','bennett'])
team('childe-national','{childe} 國家隊','A',['國家隊'],
  ['childe','kazuha|xilonen~.92|sucrose~.88|lynette~.85','xiangling','bennett'])
team('childe-hex','{childe} 魔女會','A',['魔女會','蒸發'],
  ['childe','xiangling|xilonen~.9|citlali~.9|sucrose~.85','durin','nicole|bennett~.92|mona~.85'])
team('childe-freeze','{childe} 凍結','B',['凍結'],
  ['childe','furina|mona~.9|yelan~.9|xingqiu~.88','citlali|rosaria~.82|kaeya~.8','escoffier|jean~.85|xilonen~.85'])
team('chasca-swirl','{chasca} 蒸發','A',['蒸發'],
  ['chasca@1|chasca~.85','xilonen|zhongli~.88','furina|ororon~.9|shenhe~.85|sara~.85','bennett|mavuika~.95|iansan~.92'], gw='RX')
team('dehya-burn','{dehya} 燃燒','B',['燃燒'],
  ['dehya','wriothesley|ayaka~.9|ganyu~.9|lohen~.9','emilie|nahida~.9','bennett|nicole~.9'])

# ======== 融化 ========
team('wrio-revmelt','{wriothesley} 逆融化','A',['融化'],
  ['wriothesley|ganyu~.95|hutao~1','thoma|xiangling~1|traveler-pyro~.9|citlali~.95','bennett','kazuha|sucrose~.9'], gw='RX')
team('ganyu-melt','{ganyu} 融化','A',['融化'],
  ['ganyu','mavuika|xiangling~.9','bennett','xilonen|zhongli~.9|lanyan~.88|sucrose~.85'])
team('shenhe-melt','{wriothesley} 融化','B',['融化'],
  ['wriothesley','shenhe','xiangling','bennett'])
team('aloy-melt','{aloy} 融化','C',['融化'],
  ['aloy','rosaria','xiangling','bennett'])
team('kaeya-melt','{kaeya} 四星融化','C',['融化','平民'],
  ['kaeya|chongyun~1','rosaria','xiangling','bennett'])
team('lyney-vape','{lyney} 蒸發','B',['蒸發'],
  ['lyney','furina','kazuha|xilonen~.95|sucrose~.9|zhongli~.88','bennett'])

# ======== 超載／雷 ========
team('varesa-overload','{varesa} 超載','A',['超載','下落'],
  ['varesa','iansan|bennett~.9','mavuika|durin~.95|xiangling~.85|traveler-pyro~.82','chevreuse@6|chevreuse~.88'], gw='RX')
team('varesa-plunge','{varesa} 下落','A',['下落','雷'],
  ['varesa','iansan|bennett~.9','furina|mona~.88|xilonen~.9','xianyun'])
team('varesa-agg','{varesa} 激化','A',['激化'],
  ['varesa','iansan|fischl~.9|sara~.88','nahida|baizhu~.9|collei~.85|kirara~.85','xilonen|zhongli~.9|lanyan~.88'])
team('travpyro-overload','{traveler-pyro} 超載','B',['超載'],
  ['traveler-pyro','varesa','iansan','chevreuse'])
team('clorinde-overload','{clorinde} 超載','A',['超載'],
  ['clorinde','chevreuse|bennett~.9','durin|mavuika~.95|thoma~.85|traveler-pyro~.85','nicole|fischl~.9|bennett~.9'])
team('clorinde-agg','{clorinde} 激化','A',['激化'],
  ['clorinde','fischl|yae~.95|iansan~.88|sara~.85','nahida|traveler-dendro~.85|collei~.85|baizhu~.88','xilonen|kazuha~.95|lanyan~.9|zhongli~.88'])
team('dehya-overload','{dehya}＋{lyney} 超載','B',['超載'],
  ['dehya','lyney|clorinde~.95','yae|fischl~.92|raiden~.9|beidou~.88','chevreuse'])
team('raiden-sara','{raiden}＋{sara}','A',['超載','雷'],
  ['raiden','sara','chevreuse@6|chevreuse~.85','bennett'])
team('raiden-national','{raiden} 國家隊','S',['國家隊','平民友善'],
  ['raiden','xingqiu|yelan~.97','xiangling','bennett|jean~.85|lynette~.85'],
  note='{raiden}全隊回能，配{xiangling}、{xingqiu}、{bennett}經典打法。')
team('raiden-hydro','{raiden} 雙水','A',['雷','水'],
  ['raiden','furina','yelan|xingqiu~.92|bennett~.88','jean|xianyun~.92|sayu~.85'])
team('eula-phys','{eula} 超導','B',['超導','物理'],
  ['eula','raiden|ineffa~.92|fischl~.85','furina','mika@6|mika~.92|escoffier~.92'], gw='RX')
team('eula-freeze','{eula} 凍結','B',['凍結','物理'],
  ['eula','rosaria@6|rosaria~.85|mika~.85|citlali~.88','escoffier','furina'])
team('eula-f2p','{eula} 平民超導','C',['超導','平民'],
  ['eula','traveler-electro','bennett','diona'])

# ======== 燃燒／綻放／草 ========
team('travpyro-burn','{traveler-pyro} 燃燒','B',['燃燒'],
  ['traveler-pyro|chongyun~.9','kinich|emilie~1','emilie|xiangling~1','bennett'])
team('alhaitham-agg','{alhaitham} 激化','A',['激化'],
  ['alhaitham','nahida|baizhu~.9|traveler-dendro~.85|collei~.85','yae|raiden~.92|fischl~.92','zhongli|shinobu~.92|kirara~.9|beidou~.85'], gw='RX')
team('alhaitham-hyper','{alhaitham} 超綻放','A',['超綻放'],
  ['alhaitham','lauma|nahida~1|collei~.85|traveler-dendro~.85','xingqiu|yelan~.95|furina~.92','shinobu|ineffa~.92|raiden~.9'])
team('cyno-quicken','{cyno} 激化','B',['激化'],
  ['cyno','fischl','nahida','baizhu|xilonen~.9'], sus=3, flex='furina~.9|kazuha~.88')
team('cyno-hyper','{cyno} 超綻放','A',['超綻放','激化'],
  ['cyno','furina|yelan~.92|xingqiu~.9','nahida|traveler-dendro~.85|collei~.85','baizhu|jean~.88|xianyun~.88|shinobu~.88'])
team('tighnari-spread','{tighnari} 蔓激化','A',['激化'],
  ['tighnari','nahida|traveler-dendro~.85|collei~.85','yae|fischl~.92|raiden~.9|shinobu~.88','zhongli|baizhu~.95|kirara~.9'], gw='RX')
team('keqing-agg','{keqing} 激化','A',['激化'],
  ['keqing','fischl|yae~.95|shinobu~.88|sara~.85','nahida|baizhu~.9|collei~.85|traveler-dendro~.85','xilonen|kazuha~.92|zhongli~.9|lanyan~.88'])
team('lisa-quicken','{lisa} 激化','C',['激化'],
  ['lisa','nahida','baizhu','shinobu'])
team('dori-quicken','{dori} 激化','C',['激化','平民'],
  ['dori|sayu~1','shinobu','nahida','sayu|fischl~1'])
team('kirara-quicken','{kirara} 四星激化','C',['激化','平民'],
  ['kirara@6|kirara~.9','sucrose','fischl','beidou'])
team('nilou-superbloom','{nilou} 綻放','S',['綻放'],
  ['nilou','kokomi|barbara~.88','nahida|baizhu~.9|collei~.82|traveler-dendro~.82','lauma|collei~.85|traveler-dendro~.85'],
  note='水草純綻放，豐穰之核傷害極高；隊上只能放水、草角色。', gw='RX')
team('nilou-bloom','{nilou} 平民綻放','B',['綻放','平民'],
  ['nilou','barbara|xingqiu~.95','collei|yaoyao~.95|kaveh~.92|kirara~.92','traveler-dendro|yaoyao~.95|kaveh~.92|kirara~.92'])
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
team('beidou-ec','{beidou} 四星超導擴散','B',['感電','平民'],
  ['beidou','sucrose|heizou~.95','xingqiu','ororon|fischl~1|shinobu~.9|lisa~.85'])

# ======== 岩 ========
team('itto-mono','{itto} 純岩','B',['岩'],
  ['itto|noelle@6~.9','chiori|albedo~.95|ningguang~.85','gorou','zhongli|baizhu~.9|layla~.88|diona~.88|ningguang~.85|albedo~.85'], sus=3, flex='illuga~.95|xilonen~1')
team('navia-plunge','{navia} 下落','A',['岩','下落'],
  ['navia','linnea|zhongli~.88|chiori~.88|ineffa~.88','furina|columbina~.95','xianyun'])
team('navia-geo','{navia} 結晶','B',['岩'],
  ['navia','furina|xingqiu~.88','xilonen|zhongli~.88|chiori~.9|illuga~.92','bennett|xiangling~.88|chevreuse~.88'])
team('noelle-geo','{noelle} 岩水','B',['岩'],
  ['noelle@1|noelle~.85','furina','xilonen|navia~.9|albedo~.9|yunjin~.9','yelan|xingqiu~.9|sigewinne~.88'])
team('xinyan-geo','{xinyan} 火岩','C',['岩','火'],
  ['xinyan@6|xinyan~.85','gorou','albedo','bennett'])
team('klee-geo','{klee} 蒸發','B',['蒸發','火'],
  ['klee','furina','sigewinne|xilonen~.95|jean~.88','albedo|sucrose~.9|mona~.88'])
team('kachina-pyro','{kachina}＋{navia} 火岩','B',['岩'],
  ['kachina','navia','xiangling','bennett'])
team('kachina-hydro','{kachina} 岩水','C',['岩'],
  ['kachina','noelle','chiori','furina'])
team('gorou-geo','{noelle} 平民岩','C',['岩','平民'],
  ['noelle@6|noelle~.88','gorou','yunjin','candace|xingqiu~.95|bennett~.9'])

# ======== 風 ========
team('venti-lc','{venti} 月感電','A',['月感電','擴散'],
  ['venti','fischl','ineffa','columbina|aino~.9|xingqiu~.85|yelan~.85'])
team('xiao-plunge','{xiao} 下落','A',['下落','風'],
  ['xiao','xianyun|jean~.85','faruzan@6|faruzan~.85','furina|iansan~.9|bennett~.9|zhongli~.88'])
team('xiao-hex','{xiao} 魔女會','B',['魔女會','風'],
  ['xiao','faruzan|prune~.95|venti~.9|mona~.85','durin|fischl~.85|venti~.85','nicole|bennett~.9'])
team('wanderer','{wanderer} 風系主C','B',['風'],
  ['wanderer','ororon|fischl~.95|yae~.95|raiden~.9','furina|yelan~.92|xingqiu~.9','xianyun|jean~.9|sayu~.85'])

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
  '{anastasya}長按 E 進入攻擊型站場輸出；{danica}降冰雷抗、加攻並提供護盾。': (
    '{anastasya}はスキル長押しでアタッカー型として表で戦う。{danica}は氷・雷耐性ダウン、攻撃力バフ、シールドを担当。',
    '{anastasya} holds Skill to enter her attacker form and stay on-field; {danica} shreds Cryo/Electro RES, buffs ATK and shields.'),
  '{danica}攻擊型無法給盾（4 命前），由{valeriy}負責護盾。': (
    '{danica}はアタッカー型ではシールドを張れない（4凸未満）ため、{valeriy}がシールドを担当。',
    '{danica} cannot shield in attacker form (before C4), so {valeriy} provides the shield.'),
  '冰系': ('氷', 'Cryo'),
  '雷系': ('雷', 'Electro'),
  '平民月綻放': ('無課金月開花', 'F2P Lunar-Bloom'),
  '星爍月感電': ('星電導＋月感電', 'Stellar + Lunar-Charged'),
  '平民月結晶': ('無課金月結晶', 'F2P Lunar-Crystallize'),
  '下落融化': ('落下溶解', 'Plunge Melt'),
  '聚怪凍結': ('集敵凍結', 'Grouping Freeze'),
  '燃燒融化': ('燃焼溶解', 'Burning Melt'),
  '燃燒蒸發': ('燃焼蒸発', 'Burning Vaporize'),
  '雙水': ('ダブル水', 'Double Hydro'),
  '元素爆發凍結': ('元素爆発凍結', 'Burst Freeze'),
  '後台星超導': ('裏星電導', 'Off-field Stellar-Conduct'),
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
  '四星超導擴散': ('星4感電拡散', 'All-4★ EC Swirl'),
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
