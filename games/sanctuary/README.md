# 血塗られた聖域の入力探索

このディレクトリで実行する。macOSのarm64、Rust、Python 3.13、Git、curl、unzipを使用。取得物、生成セーブ、記録、動画はGit対象外の`.local/`に置く。実験結果は[レポート](../../reports/sanctuary.md)、入力・経路の除外条件は[探索空間の監査](../../reports/sanctuary-space.md)を参照。

入口前から記録確定までの通し検証には、この順に実行する。実験用セーブは条件Gを使う。初回セットアップ後は最後のコマンドで高速3回、通常速度1回、描画ログの一致を確認できる。既存の録画は再利用する。

```sh
sh setup.sh
sh movie-setup.sh
python3 profile.py G
python3 confirm.py turnearly.txt
```

全編は`.local/turnearly.txt.mp4`、再挑戦時に消える語り7か所のみ省いた版は`.local/turnearly.txt.repeat.mp4`。計時値と区間ごとの更新数は`turnearly.json`、通常速度の実測値は`turnearly-normal.json`にある。別乱数での再走には`flareup.txt`を使う。検証と録画はこの入力だけ乱数329030、それ以外は12345で実行する。

[通常進行相当のセーブの検証](../../reports/sanctuary-start.md)は、原作データから所持品とフラグを生成し、小屋の扉から通常入力でセーブする。次のコマンドはGを上書きしない。storyで始まる入力は小屋で保存した `.local/story/door.dat` を使用する。

```sh
python3 storysave.py
python3 storyrun.py
python3 confirm.py story5998.txt
python3 confirm.py story5941.txt
python3 confirm.py story5939.txt
python3 confirm.py story5938.txt
python3 confirm.py story5918.txt
python3 curvecheck.py
python3 confirm.py story5910.txt
```

地下1階のカプセル取得から地下3階の最初の爆弾の起動までを再探索する場合は、上記の小屋のセーブを生成してからGで次を実行する。

```sh
python3 centersplice.py
python3 centerdash.py
python3 centerhold.py
python3 centerxp.py
python3 centerxpcheck.py
python3 firstcoast.py
python3 earlycoast.py
python3 coastjoin.py
python3 coastcheck.py
python3 coastcontrol.py
python3 shortfall.py
python3 rightfall.py
python3 shortjoin.py
python3 shortmesa.py
python3 shortexit.py
python3 ledgecurve.py
python3 curvejoin.py
python3 curvecheck.py
python3 delayedturn.py
python3 delayrise.py
python3 delaycheck.py
python3 mesaline.py
python3 pairedcoast.py
python3 mesatwin.py
python3 mesatwincheck.py
python3 flatrock.py
python3 rocksplice.py
python3 rocksplicecheck.py
python3 shaftcross.py
python3 shaftcrosscheck.py
python3 capsuleturn.py
python3 capsulecatch.py
python3 capsulecoast.py
python3 capsulecoastcheck.py
python3 orbitrear.py
python3 orbitfront.py
python3 orbittrim.py
python3 orbitshiftcheck.py
python3 orbitadapt.py
python3 orbitheal.py
python3 curlyoffset.py
python3 blastdrift.py
python3 blastgrade.py
python3 blastomit.py
python3 blastarcjoin.py
python3 blastarcfast.py
python3 blastarccheck.py
python3 liftmissiles.py
python3 blastarcend.py
python3 blastarcseed.py
python3 blastarcdoor.py
python3 blastdoorcheck.py
python3 blastpressaim.py
python3 pressapproach.py
python3 pressapproachcheck.py
python3 pressadapt.py
python3 pressbranch.py
python3 pressenemy.py
python3 crownpulse.py
python3 crownspare.py
python3 crownwing.py
python3 wingeyes.py
python3 winglift.py
python3 wingfinal.py
python3 wingstock.py
python3 orbitlift.py
python3 orbitentry.py
python3 orbitsplash.py
python3 splashstep.py
python3 splashcheck.py
python3 splashfour.py
python3 splashland.py
python3 splashface.py
python3 stairtouch.py
python3 stairgate.py
python3 stairverify.py
python3 mesarange.py
python3 mesahandoff.py
python3 mesatiming.py
python3 mesaimpact.py
python3 buteimpact.py
python3 buteswitch.py
python3 buteheight.py
python3 buteangle.py
python3 buterng.py
python3 butepress.py
python3 butelink.py
python3 buteaim.py
python3 buteadapt.py
python3 buteretreat.py
python3 butedodge.py
python3 buteup.py
python3 buteback.py
python3 buteholdout.py
python3 butehop.py
python3 ridgefire.py
python3 ridgeentry.py
python3 ridgeshot.py
python3 ridgepair.py
python3 ridgeverify.py
python3 ridgedrop.py
python3 ridgepulse.py
python3 pulseverify.py
python3 eyeclose.py
python3 eyelinger.py
python3 eyeproof.py
python3 eyealign.py
python3 eyeascent.py
python3 eyedevil.py
python3 eyelevel.py
python3 eyesave.py
python3 verify.py eyesave20.txt
python3 verify.py eyesave24.txt
python3 eyedelta.py
python3 eyeweave.py
python3 eyeprime.py
python3 eyecrossfire.py
python3 archlaunch.py
python3 archfire.py
python3 archsync.py
python3 archstatus.py
python3 archammo.py
python3 archverify.py
python3 archreach.py
python3 archrange.py
python3 archskip.py
python3 archfollow.py
python3 archcheck.py
python3 archdash.py
python3 archfinish.py
python3 archpixel.py
python3 archwindow.py
python3 archband.py
python3 archhistory.py
python3 archhidden.py
python3 archreshoot.py
python3 archshock.py
python3 dropalign.py
python3 dropshot.py
python3 dropverify.py
python3 dropdive.py
python3 dropcenter.py
python3 dropwell.py
python3 dropcorner.py
python3 dropbound.py
python3 mesafront.py
python3 mesasecond.py
python3 mesacarry.py
python3 mesarelease.py
python3 mesapickup.py
python3 mesalow.py
python3 mesaretreat.py
python3 mesapause.py
python3 mesafinish.py
python3 mesabrake.py
python3 mesaband.py
python3 mesapress.py
python3 mesavalidate.py
python3 mesatandem.py
python3 mesaeight.py
python3 mesafinal.py
python3 mesamenus.py
python3 mesacross.py
python3 mesalate.py
python3 mesalatetest.py
python3 presscycle.py
python3 presscouple.py
python3 presspaircheck.py
python3 presstriple.py
python3 presschain.py
python3 presschainhits.py
python3 pressstock.py
python3 pressstockcheck.py
python3 pressclock.py
python3 pressdeep.py
python3 mesahold.py
python3 mesabrace.py
python3 mesaholdcheck.py
python3 mesahp.py
python3 crownside.py
python3 crownpause.py
python3 crownpausecheck.py
python3 crownburst.py
python3 crowncast.py
python3 crowneye.py
python3 crownearly.py
python3 crownfour.py
python3 crownfourcheck.py
python3 crownshort.py
python3 crownshortcheck.py
python3 crownshaft.py
python3 shaftcatch.py
python3 shaftair.py
python3 shaftrejoin.py
python3 shaftrejoincheck.py
python3 shaftxp.py
python3 shaftwait.py
python3 shaftadapt.py
python3 shaftrock.py
python3 ridgefirst.py
python3 ridgeprime.py
python3 ridgecaps.py
python3 ridgeprior.py
python3 ridgelast.py
python3 ridgecover.py
python3 ridgeitems.py
python3 ridgecovercheck.py
python3 ridgecrossing.py
python3 ridgeempty.py
python3 ridgeemptycheck.py
python3 ridgebrace.py
python3 ridgeledge.py
python3 ridgeglide.py
python3 ridgelanding.py
python3 ridgeguard.py
python3 ridgeguardend.py
python3 ridgepresscheck.py
python3 ridgefight.py
python3 ridgeescape.py
python3 ridgefall.py
python3 ridgefallcheck.py
python3 ridgeballos.py
python3 pulseface.py
python3 pulsesync.py
python3 pulseaim.py
python3 pulseduo.py
python3 pulseextra.py
python3 pulselast.py
python3 pulseend.py
python3 pulsefinishcheck.py
python3 pulseclimb.py
python3 pulseclimbcheck.py
python3 pulsewing.py
python3 pulsewingcheck.py
python3 pulsevolley.py
python3 pulsevolleycheck.py
python3 driftlift.py
python3 driftrock.py
python3 driftrockjoin.py
python3 driftrockcheck.py
python3 drifttolerance.py
python3 driftvault.py
python3 driftbrake.py
python3 driftbrakecheck.py
python3 driftretry.py
python3 driftpair.py
python3 driftcarry.py
python3 driftpass.py
python3 flareangle.py
python3 flarecoast.py
python3 flareland.py
python3 flarerest.py
python3 flarehalt.py
python3 flarecheck.py
python3 flarepass.py
python3 flarewing.py
python3 flarelift.py
python3 flareloop.py
python3 flareexit.py
python3 flarecenter.py
python3 flareup.py
python3 verify.py flareup.txt
python3 movie.py flareup.txt
python3 flarehold.py
python3 flareeye.py
python3 salvoarc.py
python3 salvoledge.py
python3 salvoslope.py
python3 salvojump.py
python3 salvowall.py
python3 salvoback.py
python3 salvoturn.py
python3 salvoprime.py
python3 salvohop.py
python3 salvogem.py
python3 salvopair.py
python3 salvostop.py
python3 salvosave.py
python3 salvocontrol.py
python3 salvodrop.py
python3 salvoapply.py
python3 salvolife.py
python3 breachmap.py
python3 breachroof.py
python3 breachjump.py
python3 breachfire.py
python3 breachlaunch.py
python3 breachxp.py
python3 breachloot.py
python3 breachfield.py
python3 breachburst.py
python3 breachprior.py
python3 breachpair.py
python3 breachwait.py
python3 breachsnake.py
python3 breachfall.py
python3 breachmix.py
python3 arcflight.py
python3 arcclear.py
python3 arcinvert.py
python3 arcfinish.py
python3 confirm.py arcfinish.txt
python3 arccontrol.py
python3 arcsecond.py
python3 arceye.py
python3 orbitbatshot.py
python3 orbitbatlift.py
python3 orbitbatend.py
python3 orbitbatface.py
python3 orbitreload.py
python3 orbitjet.py
python3 orbitpayload.py
python3 orbitextra.py
python3 orbitcool.py
python3 orbitlastjet.py
python3 orbitfinishjet.py
python3 orbitjetcheck.py
python3 orbitjetseed.py
python3 orbitanchor.py
python3 orbitwalltime.py
python3 orbitthorn.py
python3 orbitthornfire.py
python3 orbitclimbcut.py
python3 orbitclimbfuel.py
python3 orbitclimbshot.py
python3 orbitclimbrear.py
python3 orbitclimbxp.py
python3 orbitclimbpair.py
python3 orbitclimbburst.py
python3 orbitclimbside.py
python3 orbitclimbline.py
python3 orbitclimbjump.py
python3 orbitclimbbelow.py
python3 orbitclimbmissile.py
python3 orbitclimbcross.py
python3 orbitclimbjet.py
python3 orbitclimbjoin.py
python3 orbitopening.py
python3 orbitcoast.py
python3 crowndive.py
python3 crownstream.py
python3 crownstreamshot.py
python3 crownstreamstop.py
python3 crownstreambat.py
python3 crownstreamend.py
python3 crownstreamshift.py
python3 crownstreamburst.py
python3 crownstreamcheck.py
python3 crownstreamseed.py
python3 crownstreampulse.py
python3 crownstreamsecond.py
python3 crownstreamorbit.py
python3 crownstreamlast.py
python3 crownstreamwalk.py
python3 crownstreamtail.py
python3 crowntailcheck.py
python3 crowntailseed.py
python3 driftdeath.py
python3 crowntailammo.py
python3 crowntailcarry.py
python3 crowntailsecond.py
python3 crowntailodd.py
python3 crowntailalign.py
python3 crowntailxp.py
python3 crowntailsave.py
python3 crowntailfinish.py
python3 crownaligncheck.py
python3 crownpresscheck.py
python3 crownalignseed.py
python3 crownlongshot.py
python3 crownlatepair.py
python3 crowngroundpair.py
python3 mesadive.py
python3 mesahurtjet.py
python3 mesahurtfire.py
python3 mesahurtnext.py
python3 mesahurtloot.py
python3 mesahurtglide.py
python3 mesahurtbrake.py
python3 mesahurtshot.py
python3 mesahurtjump.py
python3 mesahurtchain.py
python3 mesahurtexit.py
python3 mesahurtrng.py
python3 mesahurtrush.py
python3 mesahurtpair.py
python3 mesahurteye.py
python3 mesahurtpress.py
python3 mesahurtbat.py
python3 mesahurtlift.py
python3 mesahurtseed.py
python3 mesaride.py
python3 mesaridehop.py
python3 mesafloat.py
python3 mesahover.py
python3 mesahoveraim.py
python3 mesahoverbeam.py
python3 mesahoverguard.py
python3 mesahoverexit.py
python3 confirm.py mesahoverfinish.txt
python3 mesahovercheck.py
python3 mesahoverearly.py
python3 mesahoversave.py
python3 confirm.py mesahoverfast.txt
python3 mesahoverfastcheck.py
python3 mesahovercenter.py
python3 mesahoverfollow.py
python3 mesahoverwindow.py
python3 salvoapproach.py
python3 salvocoastline.py
python3 salvowallshift.py
python3 snakeright.py
python3 snakeflank.py
python3 snakeflanktime.py
python3 snakeflankgate.py
python3 snakeflankcheck.py
python3 snakeledgefire.py
python3 snakeledgehold.py
python3 snakeledgecheck.py
python3 snakeledgeretry.py
python3 snakedouble.py
python3 snakemesa.py
python3 curlyfall.py
python3 curlypulse.py
python3 curlypulsecheck.py
python3 curlyshaft.py
python3 curlyshort.py
python3 curlywindow.py
python3 curlycross.py
python3 movie.py curlyseven.txt
python3 curlyrapid.py
python3 curlyrapidjoin.py
python3 curlydevil.py
python3 curlyeye.py
python3 curlyeyeburst.py
python3 curlyeyepair.py
python3 curlyheal.py
python3 curlyheart.py
python3 curlyspawn.py
python3 curlythird.py
python3 curlyrise.py
python3 curlylift.py
python3 curlyfourth.py
python3 curlyturn.py
python3 curlyend.py
python3 curlyimpact.py
python3 curlyrange.py
python3 curlycarry.py
python3 curlyweave.py
python3 curlyfinishcheck.py
python3 curlymesafront.py
python3 curlyline.py
python3 curlyreserve.py
python3 curlystock.py
python3 curlyfinishwindow.py
python3 curlyvolley.py
python3 curlyflight.py
python3 curlyeighth.py
python3 volleyfinishcheck.py
python3 volleywindow.py
python3 volleygate.py
python3 volleyspread.py
python3 volleylate.py
python3 volleyspare.py
python3 volleyheart.py
python3 volleyhall.py
python3 volleynine.py
python3 ninefinishcheck.py
python3 ninestep.py
python3 ninelink.py
python3 stepfinishcheck.py
python3 stepwalk.py
python3 walkfinishcheck.py
python3 walkjump.py
python3 walkcapsule.py
python3 walkdrift.py
python3 walkalign.py
python3 walkpair.py
python3 pairfinishcheck.py
python3 pairdrops.py
python3 pairearly.py
python3 pairwait.py
python3 pairturn.py
python3 pairchoice.py
python3 paireye.py
python3 pairleave.py
python3 paireyefire.py
python3 gazecheck.py
python3 gazeflight.py
python3 gazespare.py
python3 gazesecond.py
python3 gazeclose.py
python3 gazeorder.py
python3 ordercontrol.py
python3 ordercheck.py
python3 orderroom.py
python3 orderarc.py
python3 orderflight.py
python3 orderdouble.py
python3 orderheight.py
python3 orderspeed.py
python3 orderoffset.py
python3 ordertriple.py
python3 orderangle.py
python3 orderdrop.py
python3 dropcheck.py
python3 dropwallalign.py
python3 dropevade.py
python3 dropturn.py
python3 dropjoin.py
python3 wallcheck.py
python3 wallpress.py
python3 wallfuel.py
python3 wallswap.py
python3 wallwalk.py
python3 wallfall.py
python3 wallbend.py
python3 wallendcheck.py
python3 walljump.py
python3 walllate.py
python3 wallshot.py
python3 wallreact.py
python3 wallafter.py
python3 wallreserve.py
python3 wallreturn.py
python3 wallstock.py
python3 wallomit.py
python3 wallsingle.py
python3 wallwait.py
python3 wallfinish.py
python3 wallland.py
python3 landcheck.py
python3 landroom.py
python3 landammo.py
python3 landmesa.py
python3 landgain.py
python3 landburst.py
python3 landbrake.py
python3 landalign.py
python3 landmatch.py
python3 landbolt.py
python3 landslots.py
python3 landcover.py
python3 covercheck.py
python3 coverburst.py
python3 coverexit.py
python3 coverflight.py
python3 coverrock.py
python3 coverdive.py
python3 exitmesa.py
python3 exitgate.py
python3 exitshot.py
python3 exitjoin.py
python3 exitwait.py
python3 exitwall.py
python3 exitcheck.py
python3 exitfuse.py
python3 exitpair.py
python3 exitfastcheck.py
python3 exithit.py
python3 exitair.py
python3 exitarrow.py
python3 exitline.py
python3 exitdouble.py
python3 shaftlip.py
python3 lipcheck.py
python3 lipdive.py
python3 lipgem.py
python3 lipdrops.py
python3 lipcurve.py
python3 lipcorner.py
python3 lipverify.py
python3 liprelease.py
python3 lipammo.py
python3 bendfall.py
python3 bendbrake.py
python3 bendpass.py
python3 bendcheck.py
python3 bendledge.py
python3 bendgap.py
python3 bendrock.py
python3 bendheight.py
python3 ledgestone.py
python3 ledgepass.py
python3 ledgecheck.py
python3 ledgeentry.py
python3 ledgehit.py
python3 ledgeslope.py
python3 ledgeramp.py
python3 ledgefast.py
python3 ledgeverify.py
python3 ledgearcshot.py
python3 ledgeadapt.py
python3 ledgecompare.py
python3 shelfreach.py
python3 shelfshot.py
python3 shelfglide.py
python3 shelfpulse.py
python3 shelflaunch.py
python3 shelffuel.py
python3 shelfhit.py
python3 shelfarrow.py
python3 shelfxp.py
python3 shelfburst.py
python3 shelffuse.py
python3 shelfearly.py
python3 eyefront.py
python3 eyevolley.py
python3 eyeclimb.py
python3 eyesingle.py
python3 eyechain.py
python3 eyeroom.py
python3 eyehover.py
python3 eyebrief.py
python3 eyebend.py
python3 eyeinterrupt.py
python3 eyepierce.py
python3 eyecontact.py
python3 pressplunge.py
python3 presselbow.py
python3 confirm.py presselbow.txt
python3 presselbowcheck.py
python3 hallcoast.py
python3 confirm.py hallcoast.txt
python3 hallcoastcheck.py
python3 pressweave.py
python3 hallrise.py
python3 confirm.py hallrise.txt
python3 hallrisecheck.py
python3 presscrossfire.py
python3 confirm.py presscrossfire.txt
python3 presscrosscheck.py
python3 pressbute.py
python3 confirm.py pressbute.txt
python3 pressbutecheck.py
python3 presscrosshits.py
python3 presslift.py
python3 presspivot.py
python3 pressfloat.py
python3 pressglide.py
python3 confirm.py pressglide.txt
python3 pressglidecheck.py
python3 eyebridge.py
python3 pressglidehits.py
python3 pressbend.py
python3 gatevolley.py
python3 gateburst.py
python3 gatephase.py
python3 gatedip.py
python3 gateaudit.py
python3 gatecrest.py
python3 turnpulse.py
python3 turndive.py
python3 turnearly.py
python3 confirm.py turnearly.txt
python3 turnearlycheck.py
python3 cornerdrive.py
python3 shaftkick.py
python3 turnlimits.py
python3 turnadapt.py
python3 ridgeadapt.py
python3 ridgefuel.py
python3 weaponroutes.py
python3 floorarms.py
python3 bubblepath.py
python3 gunshaft.py
python3 gunrecoil.py
python3 gunburst.py
python3 gunseeds.py
python3 armroles.py
python3 armreturn.py
python3 bladetiming.py
python3 bladerocket.py
python3 armammo.py
```

下記は保存したボロス戦の入力からの再探索と、時刻・乱数を変えた比較。

```sh
python3 orbitturn.py
python3 orbitbreed.py
python3 orbitwindow.py
python3 orbitphase.py
python3 orbitfloor.py
python3 orbitreturn.py
python3 orbitreturncheck.py
python3 exitfall.py
python3 exitjump.py
python3 exitjumpcheck.py
python3 trimroute.py
python3 trimstack.py
python3 trimsixcheck.py
python3 twindive.py
python3 twinloft.py
python3 twindivefire.py
python3 twinburst.py
python3 twinfinishfire.py
python3 twinland.py
python3 twinfall.py
python3 twinchest.py
python3 twinhammer.py
python3 twinhammercheck.py
python3 hammerdrum.py
python3 hammerdrumcheck.py
python3 hammerfloat.py
python3 hammerhang.py
python3 hammerreturn.py
python3 hammerreturncheck.py
python3 gapcarry.py
python3 gapfire.py
python3 gaplink.py
python3 gapalign.py
python3 gaprise.py
python3 gapjump.py
python3 gapfall.py
python3 gapfallcheck.py
python3 ledgehop.py
python3 ledgefly.py
python3 ledgeexit.py
python3 ledgeexitcheck.py
python3 rockhandoff.py 256001 32 0 2 8 24
python3 rockhandoff.py 257001 64 0 2
python3 rockpaircheck.py
```

以下は実験ごとの実行例。

```sh
sh setup.sh
python3 profile.py F
python3 verify.py close.txt
python3 verify.py close.txt realtime
python3 lower.py 3600 65 120
python3 rush.py 2700 65 91
python3 reconnect.py
python3 prefire.py 1920 45 251
python3 reverse.py 2048 55 124
python3 -c 'from reverse import reproduce; reproduce()'
python3 verify.py reverse.txt
python3 press.py 288 65 393
python3 verify.py press.txt
python3 verify.py press.txt realtime
python3 profile.py G
python3 verify.py press.txt
python3 volley.py 432 65 941
python3 verify.py volley.txt
python3 verify.py volley.txt realtime
python3 lastshot.py
python3 verify.py downward.txt
python3 verify.py downward.txt realtime
python3 approach.py 1536 65 29
python3 verify.py bridge.txt
python3 verify.py bridge.txt realtime
python3 tandem.py 1600 65 930
python3 retreat.py 1300 65 142
python3 -c 'from tandem import reproduce; reproduce()'
python3 verify.py retreat.txt
python3 verify.py retreat.txt realtime
python3 firstpass.py 4200 115 129
python3 aim.py 6300 96 776
python3 eyeaim.py 2400 65 77
python3 finalrush.py .local/onepass 11944 4400 90 737
python3 verify.py lap.txt
python3 verify.py lap.txt realtime
python3 tolerance.py
python3 alternate.py 1440 2 712
python3 alternate.py 1440 60 712
python3 finalrush.py .local/finishlow-712 12172 2900 60 833
sh movie-setup.sh
python3 confirm.py sidestep.txt
python3 overhead.py 2160 65 538
python3 glide.py 4800 70 199
python3 join_glide.py
cmp .local/glide-win glide.txt
python3 confirm.py glide.txt
python3 glide_tolerance.py
python3 glide_adaptive.py
python3 approach.py 1536 45 632 glide.txt
python3 bounds.py 384 10 775
python3 slope.py 1920 35 671
cmp .local/slope-win slope.txt
python3 slope_check.py
python3 confirm.py slope.txt
python3 bounce.py 128 12 667
python3 bounce.py 1280 60 667
python3 descent.py 2048 65 891
python3 takeoff.py 1280 55 983
python3 landing.py 2560 75 373
python3 landing_check.py
python3 single.py 4480 100 273
python3 align.py 2750 70
python3 -c 'from align import Path,compact,test; Path(".local/basejump").write_text(compact(test((2,102))[-1]))'
python3 finalrush.py .local/basejump 11944 2700 68 177
cp .local/win7978 grounded.txt
python3 confirm.py grounded.txt
python3 perch.py 1920 65 903
python3 contact.py 1792 54 837
python3 preserve.py 2560 75 819
python3 orbitshot.py 1664 50 117
cp .local/eye-win ring.txt
python3 confirm.py ring.txt
python3 ring_check.py
python3 farshot.py 384 20 829
python3 overlap.py 2304 60 197
python3 overlap_check.py
python3 meetup.py 4352 85 835
python3 paired.py 5100 112 914
python3 floatgate.py 1600 52 936
python3 floorwait.py 2816 85 165
python3 delayjump.py 2816 70 128
python3 reserve.py 4850 110 268
python3 returnfire.py .local/reserve14 2400 68 342
python3 crossfire.py
python3 closeeye.py
python3 quiet.py
python3 secondshot.py 1536 50 204
python3 -c 'from secondshot import Path,compact,test; Path(".local/late").write_text(compact(test((12032,16,4,59,10))[-1]))'
python3 finalrush.py .local/late 11878 1680 48 912
cp .local/win7716 overlap.txt
python3 confirm.py overlap.txt
python3 paired_check.py
python3 summit.py 1344 50 622
python3 rearm.py 896 40 655
cp .local/rearm rearm.txt
python3 confirm.py rearm.txt
python3 rearm_check.py
python3 lastpair.py 448 20 338
python3 burst.py 1536 50 773
python3 pulse.py 2048 55 934
python3 retreat_check.py
python3 rightstep.py
cmp .local/rightwin rightstep.txt
python3 confirm.py rightstep.txt
python3 rightstep_check.py
python3 firstgate.py
python3 firstpair.py
python3 firstthird.py
python3 firstjoin.py
cmp .local/firstwin firstjoin.txt
python3 confirm.py firstjoin.txt
python3 firstjoin_check.py
python3 underpass.py
python3 thirdburst.py
python3 thirdjump.py
python3 thirdreturn.py
python3 dropxp.py
cmp .local/xpwin dropxp.txt
python3 confirm.py dropxp.txt
python3 dropxp_check.py
python3 shiftboss.py
python3 shiftshot.py
python3 shiftaim.py
python3 shiftalign.py
python3 opening.py
python3 shifteyes.py
python3 eyesplit.py
python3 shiftfloor.py
python3 splitfloor.py
python3 splitend.py
python3 leftfire.py
cmp .local/leftwin leftfire.txt
python3 confirm.py leftfire.txt
python3 leftfire_check.py
python3 facing.py
python3 closefire.py
cmp .local/closewin closefire.txt
python3 confirm.py closefire.txt
python3 closefire_check.py
python3 lastturn.py
cmp .local/turnwin lastturn.txt
python3 confirm.py lastturn.txt
python3 lastturn_check.py
python3 westeyes.py
python3 westfinish.py
python3 westhit.py
python3 westleave.py
python3 westflat.py
python3 westescape.py
python3 westjump.py
python3 bladegate.py
python3 bladenear.py
python3 carry.py
python3 missilecharge.py
python3 shaft.py
python3 twinxp.py
python3 ledges.py
python3 maxlevel.py
python3 maxcheck.py
python3 maxgate.py
python3 maxpress.py
python3 maxexit.py
python3 maxeye.py
python3 exitfire.py
python3 pressfall.py
python3 confirm.py pressfall.txt
python3 pressfall_check.py
python3 maxdrops.py
python3 charged.py
python3 confirm.py charged.txt
python3 charged_check.py
python3 blastpair.py
python3 triple.py
python3 doubleblast.py
python3 earlyblast.py
python3 quickgate.py
python3 quickpress.py
python3 quickexit.py
python3 quickeyes.py
python3 quickaim.py
python3 spare.py
python3 confirm.py spare.txt
python3 recenter.py
python3 confirm.py recenter.txt
python3 recenter_check.py
python3 divepair.py
python3 airturn.py
python3 divejoin.py
python3 confirm.py divejoin.txt
python3 divejoin_check.py
python3 seam.py
python3 floordistance.py
python3 midlane.py
python3 twinmid.py
python3 midpass.py
python3 midcheck.py
python3 fastpair.py
python3 fastwall.py
python3 fastjoin.py
python3 fastsafe.py
python3 fastswap.py
python3 fastpress.py
python3 fastsecond.py
python3 fastreserve.py
python3 fastheart.py
python3 fastjump.py
python3 fastreturn.py
python3 fastfinish.py
python3 fastcycle.py
python3 earlyturn.py
python3 confirm.py fastfinish.txt
python3 confirm.py earlyturn.txt
python3 earlyturn_check.py
python3 longpair.py
python3 highpair.py
python3 highnext.py
python3 highcheck.py
python3 highmerge.py
python3 highalign.py
python3 highsave.py
python3 highboss.py
python3 highburst.py
python3 highfall.py
python3 higheyes.py
python3 confirm.py higheyes.txt
python3 higheyes_check.py
python3 prechat.py
python3 prearc.py
python3 prefinish.py
python3 prereturn.py
python3 preweapon.py
python3 confirm.py preweapon.txt
python3 preweapon_check.py
python3 skybox.py
python3 skydash.py
python3 skyturn.py
python3 skyback.py
python3 skypress.py
python3 skyjump.py
python3 skyphase.py
python3 skyfirst.py
python3 skyeyes.py
python3 skychain.py
python3 skysync.py
python3 skyheal.py
python3 confirm.py skyheal.txt
python3 skyheal_check.py
python3 skyguard.py
python3 skyland.py
python3 confirm.py skyland.txt
python3 skyland_check.py
python3 rockgap.py
python3 rockup.py
python3 rockstep.py
python3 rockjoin.py
python3 rockfly.py
python3 rockboost.py
python3 rocklift.py
python3 rockend.py
python3 rocklink.py
python3 confirm.py rocklink.txt
python3 rocklink_check.py
python3 risegap.py
python3 risexp.py
python3 risehold.py
python3 risefree.py
python3 confirm.py risefree.txt
python3 risefree_check.py
python3 pressdoor.py
python3 doorheight.py
python3 gateclock.py
python3 stairrun.py
python3 ballentry.py
python3 stairdoor.py
python3 stairfull.py
python3 confirm.py stairfull.txt
python3 entryjoin.py
python3 entrymatch.py
python3 confirm.py entrymatch.txt
python3 entrycheck.py
python3 earlydoor.py
python3 confirm.py earlydoor.txt
python3 shaftdrop.py
python3 shaftjoin.py
python3 shaftreturn.py
python3 shaftfire.py
python3 shaftedge.py
python3 shaftpress.py
python3 confirm.py shaftpress.txt
python3 shaftcheck.py
python3 shaftlive.py
python3 shaftpot.py
python3 potcheck.py
python3 eyeammo.py
python3 bonusround.py
python3 confirm.py bonusround.txt
python3 firebank.py
python3 confirm.py firebank.txt
python3 eyesalvo.py
python3 confirm.py eyesalvo.txt
python3 salvocheck.py
python3 openeye.py
python3 openjoin.py
python3 openalign.py
python3 openfinish.py
python3 confirm.py openfinish.txt
python3 lastdash.py
python3 confirm.py lastdash.txt
python3 dashcheck.py
python3 dualfuse.py
python3 fusecross.py
python3 fusejoin.py
python3 confirm.py fusejoin.txt
python3 fusecheck.py
python3 gateline.py
python3 farwall.py
python3 capturn.py
python3 capbridge.py
python3 capjet.py
python3 capkick.py
python3 kickjoin.py
python3 confirm.py kickjoin.txt
python3 kickcheck.py
python3 stonefront.py
python3 stoneland.py
python3 stoneaim.py
python3 stonepilot.py
python3 stonecarry.py
python3 confirm.py stonecarry.txt
python3 stonecheck.py
python3 orbitshift.py
python3 orbitfire.py
python3 orbitup.py
python3 orbitside.py
python3 orbitreserve.py
python3 orbitland.py
python3 orbitlaunch.py
python3 orbitrush.py
python3 orbitclose.py
python3 orbitnear.py
python3 orbitdirect.py
python3 orbitjump.py
python3 orbitmix.py
python3 confirm.py orbitmix.txt
python3 orbitedge.py
python3 orbitbest.py
python3 confirm.py orbitbest.txt
python3 orbitcheck.py
python3 orbithits.py
python3 earlyeye.py
python3 eyepulse.py
python3 eyestock.py
python3 eyeorigin.py
python3 eyefocus.py
python3 eyepixel.py
python3 eyetrack.py
python3 eyestop.py
python3 eyebat.py
python3 eyefinish.py
python3 confirm.py eyefinish.txt
python3 eyepair.py
python3 eyeverify.py
python3 eyewait.py
python3 backboost.py
python3 backtalk.py
python3 backjoin.py
python3 backxp.py
python3 backfire.py
python3 backchest.py
python3 backfall.py
python3 backpress.py
python3 backguard.py
python3 backsafe.py
python3 backdash.py
python3 backclear.py
python3 confirm.py backclear.txt
python3 backsave.py
python3 confirm.py backsave.txt
python3 backverify.py
python3 backearly.py
python3 confirm.py backearly.txt
python3 ceilingdoor.py
python3 confirm.py ceilingdoor.txt
python3 ceilinglive.py
python3 ceilingfixed.py
python3 ceilingmenu.py
python3 confirm.py ceilingmenu.txt
python3 ceilingcheck.py
python3 ceilingseed.py
python3 ceilingchain.py
python3 secondmenu.py
python3 hillmenu.py
python3 hilldrop.py
python3 hillrelease.py
python3 hilltight.py
python3 confirm.py hillrelease.txt
python3 confirm.py hilltight.txt
python3 aftereye.py
python3 afterstock.py
python3 afterbat.py
python3 hillcheck.py
python3 seamforce.py
python3 snackdash.py
python3 snackturn.py
python3 snackjoin.py
python3 snackheal.py
python3 snackroute.py
python3 snackalign.py
python3 snackbomb.py
python3 snackexit.py
python3 snackpress.py
python3 snackfall.py
python3 snackcheck.py
python3 leftorbit.py
python3 lefttrack.py
python3 leftfinish.py
python3 leftclimb.py
python3 leftcurly.py
python3 leftreserve.py
python3 leftsave.py 4
python3 leftsave.py 6
python3 leftsave.py 8
python3 leftbudget.py
python3 leftperch.py 4
python3 leftjoin.py
python3 leftheal.py
python3 leftmirror.py
python3 leftburst.py
python3 leftlast.py
python3 leftpivot.py
python3 leftskip.py
python3 lefteight.py
python3 leftcheck.py
python3 confirm.py lefteight.txt
python3 slitshot.py
python3 slitlate.py
python3 slitdrop.py
python3 slitpair.py
python3 slitdouble.py
python3 slitrelease.py
python3 slitlink.py
python3 slitjump.py
python3 slitchest.py
python3 slitsalvo.py
python3 slitcheck.py
python3 confirm.py slitsalvo.txt
python3 arcgate.py
python3 arclane.py
python3 arctrace.py
python3 arcverify.py
python3 seamgrid.py
python3 seamreach.py
python3 gatecontact.py
python3 pressorder.py
python3 formcarry.py
python3 carryjoin.py
python3 carryfinal.py
python3 carrycheck.py
python3 ballosseed.py
python3 confirm.py carryfinal.txt
python3 risegate.py
python3 risejump.py
python3 risedrop.py
python3 risejoin.py
python3 risecheck.py
python3 risemovie.py
python3 openburst.py
python3 headalign.py
python3 headjump.py
python3 headshot.py
python3 headjoin.py
python3 headexact.py
python3 headgreen.py
python3 headxp.py
python3 headeye.py
python3 headfinal.py
python3 headclimb.py
python3 headsave.py
python3 headhop.py
python3 headcheck.py
python3 reserveeye.py
python3 reserveface.py
python3 reservelead.py
python3 reservefall.py
python3 reserveextra.py
python3 reservelast.py
python3 reservecheck.py
python3 reservebullet.py
python3 reserveextend.py
python3 reservewarm.py
python3 reservefour.py
python3 confirm.py reservelast.txt
python3 stockphase.py
python3 stockhit.py
python3 stocklift.py
python3 stockaim.py
python3 stockfinish.py
python3 stockcheck.py
python3 stockroom.py
python3 confirm.py stockfinish.txt
python3 driftfall.py
python3 driftjoin.py
python3 driftcap.py
python3 driftcheck.py
python3 confirm.py driftcap.txt
python3 driftboost.py
python3 confirm.py driftboost.txt
python3 driftsync.py
python3 confirm.py driftsync.txt
python3 driftverify.py
python3 driftearly.py
python3 confirm.py driftearly.txt
python3 driftpilot.py
python3 driftlate.py
python3 confirm.py driftlate.txt
python3 driftexit.py
python3 driftheal.py
python3 driftmovie.py
python3 highstep.py
python3 highjoin.py
python3 highswap.py
python3 confirm.py highjoin.txt
python3 highmargin.py
python3 highheal.py
python3 highxp.py
python3 highmissile.py
python3 sprintgate.py
python3 sprinttrim.py
python3 sprintair.py
python3 confirm.py sprinttrim.txt
python3 sprintcheck.py
python3 shelfjet.py
python3 shelfpass.py
python3 shelfarm.py
python3 confirm.py shelfarm.txt
python3 shelfcheck.py
python3 shelfroom.py
python3 shelfpilot.py
python3 shelfcontrol.py
python3 bypasslife.py
python3 bypassledge.py
python3 bypassfine.py
python3 bypassrope.py
python3 confirm.py bypassrope.txt
python3 bypasscheck.py
python3 bypassdive.py
python3 bypassdouble.py
python3 confirm.py bypassdouble.txt
python3 bypassproof.py
python3 bypasspilot.py
python3 slopekick.py
python3 slopejoin.py
python3 phaseammo.py
python3 phaselead.py
python3 phasebat.py
python3 phaseaim.py
python3 phasefinish.py
python3 phaseturn.py
python3 phaseshot.py
python3 phaseproof.py
python3 phasebullet.py
python3 phasejump.py
python3 phasedrop.py
python3 confirm.py phaseshot.txt
python3 verify.py phasecontrol.txt
python3 movie.py phasecontrol.txt
python3 gatevertical.py
python3 gatestair.py
python3 gateland.py
python3 gatesync.py
python3 gatepath.py
python3 gatefoe.py
python3 gatearch.py
python3 gatechest.py
python3 gatepress.py
python3 gatehold.py
python3 gatefinal.py
python3 gatefour.py
python3 gateproof.py
python3 gatepilot.py
python3 gateheal.py
python3 verify.py gatefinal.txt
python3 movie.py gatefinal.txt
python3 confirm.py gatefour.txt
python3 seamright.py
python3 seamboost.py
python3 confirm.py seamboost.txt
python3 seamglide.py
python3 seamcheck.py
python3 seamjoin.py
python3 confirm.py seamjoin.txt
python3 seamfall.py
python3 confirm.py seamfall.txt
python3 seamproof.py
python3 seamstep.py
python3 seamdoor.py
python3 confirm.py seamdoor.txt
python3 seamdoorcheck.py
python3 seamroom.py
python3 blastfirst.py
python3 blastturn.py
python3 blastland.py
python3 confirm.py blastland.txt
python3 blastseed.py
python3 blastcheck.py
python3 blastpress.py
python3 confirm.py blastpress.txt
python3 blastjump.py
python3 confirm.py blastjump.txt
python3 blastproof.py
python3 blastroom.py
python3 blastwall.py
python3 confirm.py blastwall.txt
python3 blastpilot.py
python3 blastmargin.py
python3 blastalign.py
python3 blastshot.py
python3 confirm.py blastshot.txt
python3 blastverify.py
python3 blastcause.py
python3 blastreview.py
python3 blastvideo.py
python3 blastrock.py
python3 blastcarry.py
python3 rockdoor.py
python3 rockrise.py
python3 confirm.py rockrise.txt
python3 inputspace.py
python3 keymap.py
python3 confirm.py keyboard.txt
python3 keyspace.py
python3 histories.py 16
python3 revisit.py
python3 transitions.py
python3 constraints.py
python3 markerroute.py
python3 snakesupply.py
python3 supplycross.py
python3 supplypush.py
python3 needlepress.py
python3 fullpress.py
python3 plungeshot.py
python3 dashside.py
python3 dashbeam.py
python3 dashjoin.py
python3 dashfinal.py
python3 confirm.py dashfinal.txt
python3 dashverify.py
python3 dashcarry.py
python3 confirm.py dashcarry.txt
python3 dashcarrycheck.py
python3 dashearly.py
python3 dashbridge.py
python3 verify.py dashbridge.txt
python3 movie.py dashbridge.txt
python3 dashclip.py
python3 dashexchange.py
python3 speedlimits.py
python3 speedplatform.py
python3 speedcontact.py
python3 speedattack.py
python3 speedcoast.py
python3 speedlift.py
python3 speedburst.py
python3 speedempty.py
python3 speedalign.py
python3 speedtransfer.py
python3 verify.py speedburst.txt
python3 movie.py speedburst.txt
python3 verify.py speedempty.txt
python3 movie.py speedempty.txt
python3 relayxp.py
python3 relayfall.py
python3 relayjump.py
python3 relaygap.py
python3 relayjoin.py
python3 relaysnake.py
python3 relaywait.py
python3 confirm.py relaywait.txt
python3 relaycheck.py
python3 relayfire.py
python3 relaypress.py
python3 confirm.py relaypress.txt
python3 relayproof.py
python3 relaylive.py
python3 relayholdout.py
python3 arcfire.py
python3 arcturn.py
python3 arcafter.py
python3 arcchest.py
python3 arcjoin.py
python3 arcpress.py
python3 arcearly.py
python3 arcphase.py
python3 arcskip.py
python3 arcstore.py
python3 verify.py arcstore.txt
python3 movie.py arcstore.txt
python3 arcpass.py
python3 confirm.py arcpass.txt
python3 arcproof.py
python3 boostexit.py
python3 boostreplace.py
python3 lid.py
python3 lidmenu.py
python3 lidproof.py
python3 lidbat.py
python3 lidfinish.py
python3 verify.py lidfinish.txt >lidfinish.json
python3 movie.py lidfinish.txt
python3 lidrest.py
python3 verify.py lidrest.txt >lidrest.json
python3 movie.py lidrest.txt
python3 liddrop.py
python3 verify.py liddrop.txt >liddrop.json
python3 movie.py liddrop.txt
python3 lidlast.py
python3 verify.py lidlast.txt >lidlast.json
python3 movie.py lidlast.txt
python3 lidburst.py
python3 confirm.py lidburst.txt
python3 lidpress.py
python3 verify.py lidpress.txt >lidpress.json
python3 movie.py lidpress.txt
python3 lidtrim.py
python3 confirm.py lidtrim.txt
python3 lidcheck.py
python3 lidtrace.py
python3 lidshock.py
python3 ledge.py
python3 ledgeaim.py
python3 ledgejoin.py
python3 ledgesync.py
python3 ledgekeep.py
python3 confirm.py ledgekeep.txt
python3 ledgeproof.py
python3 ledgeturn.py
python3 confirm.py snackfall.txt
python3 recordings.py
python3 profile.py F
python3 verify.py cancel.txt
python3 verify.py cancel.txt realtime
python3 capsule.py
python3 cancel.py
python3 items.py
python3 warp.py 1440 65 772
python3 boost.py
python3 tracking.py 12345
python3 evaluate.py
python3 robustness.py
python3 verify.py finish.txt
python3 verify.py finish.txt realtime
python3 verify.py recovered.txt
python3 verify.py recovered.txt realtime
python3 gates.py 400 90 456
python3 -c 'from gates import reproduce; reproduce()'
python3 combat.py 3 2440 65 121
python3 window.py 1440 55 754
python3 check.py
python3 controls.py
python3 evidence.py
python3 verify.py sanctuary.txt
python3 verify.py sanctuary.txt realtime
python3 adaptive.py 12345
python3 benchmark.py
python3 routes.py 240 40 5
python3 combat.py 3 3000 90 9
sh movie-setup.sh
python3 movie.py close.txt
python3 movie.py lower.txt
python3 movie.py reverse.txt
python3 movie.py press.txt
python3 profile.py G
python3 movie.py volley.txt
python3 movie.py downward.txt
python3 movie.py bridge.txt
python3 movie.py retreat.txt
python3 movie.py lap.txt
python3 profile.py F
python3 movie.py cancel.txt
python3 movie.py finish.txt
python3 movie.py recovered.txt
python3 movie.py sanctuary.txt
```

新規録画では再挑戦で消える道中の語り7か所だけを省いた動画も生成する。持ち物の開閉、宝箱、通路とボロス前の会話は残す。既存動画は`python3 dialogue.py lidtrim.txt`で`.local/lidtrim.txt.repeat.mp4`を生成する。既読フラグの別試験は`python3 repeatflags.py seamdoor.txt`で再生する。地下3階の回復時刻の比較はpython3 join_glide.pyを再実行すると、同じ候補・初期セーブ・実行ファイルで保存済みの組を除いて続行する。過去分も含めて録画がそろったらpython3 recordings.pyで検証し、.local/録画に一覧と連続再生リストを作る。sanctuary.txtは短縮前の比較用。

lower.pyは地下3階の下段を探索する。rush.pyでボロス第一形態の入力を生成し、reconnect.pyで下段の入力と照合して後半を再探索する。再生成した.local/close-rebuiltをclose.txtと比較する。prefire.pyは爆弾の起動順を変える実験に使う。

capsule.pyはfinish.txtからライフカプセルを取る経路を探し、.local/capsuleに保存する。cancel.pyは取得後のcapsule.txtにメニュー操作を挟み、cancel.txtの全入力と照合する。items.pyはマップと宝箱、warp.pyは地下3階の壁内イベントを調べる。boost.pyは地下2階での使用位置を先読みし、比較結果をforecast.jsonに記録する。

tracking.pyはdual.txtを基準に全区間で状態を観測し、引数のゲーム乱数で走った入力を.local/trackに乱数を付けたファイルへ保存する。evaluate.pyは3更新の入力欠落と異なる初期乱数での成否をresponse.jsonに記録する。最終戦の入力欠落から生成された.local/recovered9547がrecovered.txtに対応する。robustness.pyは操作可能な更新から別の欠落位置を抽選する。生成された.local/recovered9546がfinish.txtに対応する。window.pyはボロスの最初の天井中央通過までを武器3種で探索する。gates.pyはスネークで2個目の爆弾を起動する入力を探す。reproduce()は退避と再合流を含めてdual.txtを復元し、爆弾の作動期間を比較する。

条件Fはスネークとネメシス。条件Gは同じ構成でスーパーミサイル30発を持ち込む。先頭武器を変えて地下2階を比較するときはprofile.pyにC（シュプール）またはE（ネメシス）を渡してroutes.pyを実行し、通し検証前にFに戻す。条件AとBは落石がないため採点対象外。

controls.pyで落石フラグの有無を比較し、evidence.pyで適応操作から通し入力を再生成して全キーを照合する。adaptive.pyは乱数を指定して地下2階だけ走行し、benchmark.pyは未使用の64シードで固定入力と適応操作を比較する。routes.pyの引数は試行数、秒上限、探索シード。combat.pyは先頭にボロスの形態番号を指定し、通し入力の対応する区間までを再生してから探索する。移動探索の出力は.local/cross、戦闘探索の出力は.local/fightに形態番号を付けたファイル。録画にはuv、CMake、ffmpegが必要。音声デバイスは開かず、仮想画面だけを.local/sanctuary.txt.mp4に保存する。

上記は実行済み。初回は固定コミットのソースを取得する。初期化のたびに専用のProfile.datを生成する。check.pyは初期区間4,888更新を3回照合する。verify.pyは新規の記録ディレクトリを毎回作り、既定で高速3回、realtimeでは通常の時間制御で1回再生する。出力のsplitsは更新番号、累積tick、残HPの順。詳細ログは.local/内のtraceファイルに出力する。

入力は空白区切り。lrudが左右上下、jがジャンプ、sが射撃、pとqが次と前の武器、iが持ち物、eがEnter、ピリオドは入力なし。数字は保持更新数で省略時は1。fは先頭から1更新おきに射撃する。たとえばrjf4は右とジャンプを4更新保持し、1・3更新目に撃つ。各更新の全キーを指定するので、記載のないキーは解放される。

旧実験の再現専用。落石なしの入力を調べる場合だけ以下を実行する。

```sh
python3 profile.py B
python3 data.py Prefa2 Hell1 Hell2 Hell3 Hell42 Ostep Ballo1
python3 map.py Hell1 Hell2 Hell3
python3 run.py + 13040 100
python3 orbit.py 2100 65 112
python3 final.py 1250 40 20
python3 trim.py 400 50 7
python3 select_run.py
```

上記も実行済み。探索の3引数は試行上限、秒上限、探索乱数シード。時間はバッチ境界で判定し、進行中の試行は完了させる。trim.pyは3区間それぞれに試行上限を適用する。ゲーム乱数は12345で固定し、別条件の探索では環境変数GAME_SEEDで指定できる。

- orbit.pyはstart-orbit.txtの続きから目を破壊する入力を探し、.local/orbitに追加入力を保存する。右端から中央に戻る操作を含む到達例がfinal-start.txt。
- final.pyはfinal-start.txtに続く攻撃を探し、.local/endに追加入力を保存する。撃破後も保存まで入力が必要。探索は毎回先頭から再生する。
- trim.pyは2本目の完走例second.txtで区間を切り詰める。select_run.pyは最終戦を改善したorbit-fast.txtに採用した3か所の削除を順に適用し、best.txtと照合する。
- 録画にはuv、CMake、ffmpegを使用。以下も実行済み。SDLの仮想画面を50fpsで収録し、起動直後の3フレームを除く。音声なし。出力先は.local/best.txt.mp4と.local/first.txt.mp4。

```sh
sh movie-setup.sh
python3 movie.py close.txt
python3 movie.py best.txt
python3 movie.py first.txt
```
