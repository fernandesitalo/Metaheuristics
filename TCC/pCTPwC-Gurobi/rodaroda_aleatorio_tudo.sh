spcr="_r"
r="6"
arq_entrada="pmed"
arq_saida="out_pmed"
for ((i=15; i>10; i--))
do
python main_pCTPwC.py $arq_entrada$i $r > output_instances/r6/$arq_saida$i$spcr$r.txt
done 
r="7"
for ((i=15; i>10; i--))
do
python main_pCTPwC.py $arq_entrada$i $r > output_instances/r7/$arq_saida$i$spcr$r.txt
done 
r="8"
for ((i=15; i>10; i--))
do
python main_pCTPwC.py $arq_entrada$i $r > output_instances/r8/$arq_saida$i$spcr$r.txt
done 
