#!/usr/bin/env python3
"""Tạo Hình 5.1–5.10 từ RUN_2026.12.12_aux_hours_07.

Hình 5.1–5.8 là biểu diễn dữ liệu từ báo cáo/DEF của run;
Hình 5.9–5.10 do KLayout kết xuất trực tiếp từ GDSII.
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT/'openlane/runs/RUN_2026.12.12_aux_hours_07'
OUT = Path(__file__).resolve().parent
LEGACY = ROOT/'doc/physical/render_evidence.py'

spec=importlib.util.spec_from_file_location('physical_renderer',LEGACY)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
m.RUN=RUN
m.OUTPUT_DIR=OUT
m.FLOORPLAN_DEF=RUN/'results/floorplan/digital_clock_asic_top.def'
m.PLACEMENT_DEF=RUN/'results/placement/digital_clock_asic_top.def'
m.CTS_DEF=RUN/'results/cts/digital_clock_asic_top.def'
m.ROUTING_DEF=RUN/'results/routing/digital_clock_asic_top.def'
m.FINAL_GDS=RUN/'results/final/gds/digital_clock_asic_top.gds'
m.SYNTH_STAT=RUN/'reports/synthesis/1-synthesis.AREA_0.stat.rpt'

INK='#172333';BLUE='#2463a8';TEAL='#128475';LIGHT='#e7edf3'

def style_axis(axis,title,source):
    titles={'Floorplan, I/O placement and PDN':'Floorplan, chân I/O và mạng nguồn',
            'Detailed placement':'Phân bố ô chuẩn sau placement',
            'Clock buffer locations after CTS':'Vị trí clock buffer sau CTS'}
    axis.set_title(titles.get(title,title),fontsize=16,color=INK,weight='semibold',pad=12)
    axis.set_xlabel('x (µm)');axis.set_ylabel('y (µm)')
    axis.set_aspect('equal',adjustable='box')
    axis.grid(color=LIGHT,linewidth=.5,linestyle=':')
    stage=source.parent.name
    axis.text(0,-.11,f'RUN_2026.12.12_aux_hours_07  ·  nguồn: results/{stage}/{source.name}',
              transform=axis.transAxes,fontsize=8,color='#526276',ha='left')

m.style_axis=style_axis

def synthesis():
    report=m.SYNTH_STAT.read_text(errors='replace')
    counts={name:int(n) for name,n in re.findall(r'^\s+(sky130\S+)\s+(\d+)\s*$',report,re.M)}
    total=int(re.search(r'Number of cells:\s+(\d+)',report).group(1))
    area=float(re.search(r'Chip area.*?:\s+([0-9.]+)',report).group(1))
    ff=sum(n for name,n in counts.items() if '__df' in name)
    buf=sum(n for name,n in counts.items() if '__buf_' in name)
    inv=sum(n for name,n in counts.items() if '__inv_' in name)
    values=[ff,buf,inv,total-ff-buf-inv]
    labels=['Flip-flop','Buffer','Inverter','Tổ hợp khác']
    fig,ax=plt.subplots(figsize=(11,5.8),dpi=170)
    fig.patch.set_facecolor('white')
    bars=ax.barh(labels[::-1],values[::-1],color=[TEAL,'#738aa4','#a5b4c3',BLUE][::-1],height=.55)
    ax.bar_label(bars,labels=[f'{v:,}'.replace(',','.') for v in values[::-1]],padding=8,fontsize=12,color=INK)
    ax.set_xlim(0,max(values)*1.22);ax.set_xlabel('Số ô chuẩn',color=INK)
    ax.grid(axis='x',color=LIGHT,linestyle=':');ax.set_axisbelow(True)
    for side in ('top','right','left'):ax.spines[side].set_visible(False)
    ax.tick_params(axis='y',length=0,labelsize=12)
    area_text=f'{area:,.1f}'.replace(',','X').replace('.',',').replace('X','.')
    ax.set_title(f'Tổng hợp Yosys  |  {total:,} ô  |  {area_text} µm²'.replace(f'{total:,}',f'{total:,}'.replace(',','.')),
                 fontsize=17,color=INK,weight='semibold',pad=16)
    fig.text(.06,.02,'sky130_fd_sc_hd   •   RUN_2026.12.12_aux_hours_07   •   nguồn: synthesis/1-synthesis.AREA_0.stat.rpt',
             fontsize=8.5,color='#526276')
    fig.tight_layout(rect=(.03,.05,.98,.94))
    fig.savefig(OUT/'01_synthesis_summary.png',bbox_inches='tight',facecolor='white');plt.close(fig)

def routing():
    data=m.parse_def(m.ROUTING_DEF)
    fig,axes=plt.subplots(2,3,figsize=(12,8.4),dpi=160)
    palette={'met1':'#778da5','met2':'#1f9e89','met3':'#ec9e28','met4':'#bf4f64','met5':'#4b69d6'}
    x0,y0,x1,y1=data.die
    for ax,layer in zip(axes.flat,('met1','met2','met3','met4','met5')):
        segments=data.routes.get(layer,[])
        ax.add_collection(LineCollection(segments,colors=palette[layer],linewidths=.45,alpha=.82))
        ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,edgecolor=INK,linewidth=1))
        ax.set_xlim(x0-5,x1+5);ax.set_ylim(y0-5,y1+5);ax.set_aspect('equal')
        ax.set_xticks([]);ax.set_yticks([])
        ax.set_title(f'{layer.upper()}   ·   {len(segments):,} đoạn'.replace(',','.'),fontsize=12,color=INK)
        for s in ax.spines.values():s.set_visible(False)
    axes.flat[-1].axis('off')
    fig.suptitle('Định tuyến theo lớp kim loại',fontsize=18,color=INK,weight='semibold',y=.98)
    fig.text(.06,.02,'RUN_2026.12.12_aux_hours_07   •   nguồn: results/routing/digital_clock_asic_top.def',
             fontsize=8.5,color='#526276')
    fig.tight_layout(rect=(.02,.04,.98,.94))
    fig.savefig(OUT/'05_routing.png',bbox_inches='tight',facecolor='white');plt.close(fig)

def card(filename,title,rows,source):
    fig,ax=plt.subplots(figsize=(10,4.6),dpi=170)
    ax.axis('off');fig.patch.set_facecolor('white')
    fig.text(.06,.90,title,fontsize=18,weight='semibold',color=INK)
    y=.72
    for label,value in rows:
        fig.text(.08,y,label,fontsize=13,color=INK)
        fig.text(.88,y,str(value),fontsize=14,weight='semibold',ha='right',color=TEAL)
        fig.lines.append(plt.Line2D([.07,.91],[y-.055,y-.055],transform=fig.transFigure,color=LIGHT,lw=1))
        y-=.17
    fig.text(.06,.06,'RUN_2026.12.12_aux_hours_07   •   nguồn: '+source,fontsize=8.5,color='#526276')
    fig.savefig(OUT/filename,bbox_inches='tight',facecolor='white');plt.close(fig)

def cts():
    data=m.parse_def(m.CTS_DEF)
    fig,ax=plt.subplots(figsize=(8.5,9),dpi=170)
    m.draw_die(ax,data)
    rest=[(x,y) for name,master,x,y in data.components if not name.startswith('clkbuf')]
    clock=[(x,y) for name,master,x,y in data.components if name.startswith('clkbuf')]
    if rest:ax.scatter(*zip(*rest),s=3,c='#cbd5e1',label='Placed cells')
    if clock:ax.scatter(*zip(*clock),s=18,c='#dc2626',label=f'CTS clock buffers: {len(clock)}')
    ax.legend(loc='upper right',fontsize=8)
    m.style_axis(ax,'Clock buffer locations after CTS',data.source)
    fig.tight_layout();fig.savefig(OUT/'04_cts.png',bbox_inches='tight');plt.close(fig)

def timing():
    names=['RC min','RC max','RC nominal','Typical']
    files=['signoff/24-mca/rcx_min_sta.summary.rpt','signoff/26-mca/rcx_max_sta.summary.rpt',
           'signoff/28-mca/rcx_nom_sta.summary.rpt','signoff/29-rcx_sta.summary.rpt']
    values=[]
    for f in files:
        text=(RUN/'reports'/f).read_text(errors='replace')
        slack=[float(s) for s in re.findall(r'worst slack\s+([-0-9.]+)',text)]
        if len(slack)!=2:raise ValueError(f)
        values.append(slack)
    fig,ax=plt.subplots(figsize=(10,5.2),dpi=170)
    ax.axis('off');fig.patch.set_facecolor('white')
    ax.set_xlim(0,1);ax.set_ylim(0,1)
    ax.text(.02,.93,'STA sau định tuyến  |  clock mục tiêu 20 ns',fontsize=17,weight='semibold',color=INK)
    ax.text(.02,.77,'Điều kiện',fontsize=11,weight='semibold',color='#526276')
    ax.text(.54,.77,'Setup slack (ns)',fontsize=11,weight='semibold',color='#526276')
    ax.text(.79,.77,'Hold slack (ns)',fontsize=11,weight='semibold',color='#526276')
    for i,(name,(setup,hold)) in enumerate(zip(names,values)):
        y=.63-i*.15
        ax.text(.02,y,name,fontsize=12,color=INK)
        ax.text(.62,y,f'+{setup:.2f}',fontsize=13,weight='semibold',color=BLUE)
        ax.text(.84,y,f'+{hold:.2f}',fontsize=13,weight='semibold',color=TEAL)
        ax.plot([.02,.98],[y-.06,y-.06],color=LIGHT,lw=1)
    ax.text(.02,.03,'Nguồn: reports/signoff/*sta.summary.rpt  ·  RUN_2026.12.12_aux_hours_07',fontsize=8.5,color='#526276')
    fig.tight_layout()
    fig.savefig(OUT/'06_timing_summary.png',bbox_inches='tight');plt.close(fig)

def signoff():
    report=(RUN/'reports/manufacturability.rpt').read_text(errors='replace')
    assert 'Total Magic DRC violations is 0' in report
    assert 'Pin violations: 0' in report and 'Net violations: 0' in report
    lvs=(RUN/'reports/signoff/37-digital_clock_asic_top.lvs.rpt').read_text(errors='replace')
    assert 'Total errors = 0' in lvs
    nets=re.search(r'Number of nets:\s*(\d+)\s*\|Number of nets:\s*(\d+)',report)
    assert nets and nets.group(1)==nets.group(2)
    drt=(RUN/'reports/routing/drt.drc').read_text(errors='replace')
    # drt.drc is empty for a clean detailed route in this run.
    assert not drt.strip()
    klayout=ET.parse(RUN/'reports/signoff/drc.klayout.xml').getroot()
    assert not list(klayout.find('items'))
    card('07_drc_summary.png','Kết quả DRC',[
        ('TritonRoute','0 vi phạm'),('Magic','0 vi phạm'),('KLayout','0 vi phạm')],
        'routing/drt.drc, signoff/drc.rpt, signoff/drc.klayout.xml')
    card('08_lvs_summary.png','Kết quả LVS',[
        ('Net trong layout',nets.group(1)),('Net trong schematic',nets.group(2)),
        ('Sai khác LVS','0')],
        'reports/manufacturability.rpt, signoff/37-digital_clock_asic_top.lvs.rpt')

def gds():
    script=OUT/'render_gds_clean.py'
    for number,mode in ((9,'overview'),(10,'detail')):
        output=OUT/('09_gds_overview.png' if number==9 else '10_gds_zoom.png')
        subprocess.run(['klayout','-b','-r',str(script),'-rd',f'input={m.FINAL_GDS}',
                        '-rd',f'output={output}','-rd',f'mode={mode}'],check=True)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    synthesis()
    m.render_floorplan(m.parse_def(m.FLOORPLAN_DEF))
    m.render_placement(m.parse_def(m.PLACEMENT_DEF))
    cts()
    routing()
    timing();signoff();gds()
    for i in range(1,11):
        p=next(OUT.glob(f'{i:02}_*.png'),None)
        if p is None or p.stat().st_size<1000:raise RuntimeError(f'Missing figure {i}')
        print(p)

if __name__=='__main__':main()
