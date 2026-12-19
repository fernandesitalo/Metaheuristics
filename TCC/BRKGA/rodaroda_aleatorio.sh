#!/bin/bash 
spcr="_r"
spctl="_tl"
tl="700"
arq_entrada="pmed"
arq_saida="BRKGA_pmed"
r="6"
for ((i=1; i<=10; i++))
do
pypy3 metaheuristica-tcc-BRKGA/_main.py $arq_entrada$i $r $tl > metaheuristica-tcc-BRKGA/output_instances_met/r6/$arq_saida$i$spcr$r$spctl$tl.txt
done 
r="7"
for ((i=1; i<=10; i++))
do
pypy3 metaheuristica-tcc-BRKGA/_main.py $arq_entrada$i $r $tl > metaheuristica-tcc-BRKGA/output_instances_met/r7/$arq_saida$i$spcr$r$spctl$tl.txt
done 
r="8"
for ((i=1; i<=10; i++))
do
pypy3 metaheuristica-tcc-BRKGA/_main.py $arq_entrada$i $r $tl > metaheuristica-tcc-BRKGA/output_instances_met/r8/$arq_saida$i$spcr$r$spctl$tl.txt
done 
