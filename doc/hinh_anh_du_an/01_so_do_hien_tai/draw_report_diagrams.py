#!/usr/bin/env python3
"""Vẽ các sơ đồ báo cáo: PNG, SVG và XML có thể sửa trong draw.io.

Chạy: python3 doc/hinh_anh_du_an/01_so_do_hien_tai/draw_report_diagrams.py
"""
from pathlib import Path
from xml.etree import ElementTree as ET

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve().parent


def diagram(name, title, nodes, edges, size=(1200, 640)):
    w, h = size
    fig, ax = plt.subplots(figsize=(w/100, h/100), dpi=160)
    fig.patch.set_facecolor('white')
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis('off')
    ax.text(w/2, 43, title, ha='center', va='center', fontsize=18,
            color='black', weight='bold')
    mx = ET.Element('mxGraphModel', dx='1200', dy='800', grid='1', gridSize='10',
                    guides='1', tooltips='1', connect='1', arrows='1', fold='1',
                    page='1', pageScale='1', pageWidth=str(w), pageHeight=str(h),
                    math='0', shadow='0')
    root = ET.SubElement(mx, 'root')
    ET.SubElement(root, 'mxCell', id='0')
    ET.SubElement(root, 'mxCell', id='1', parent='0')
    title_cell = ET.SubElement(root, 'mxCell', id='title', value=title,
        style='text;html=1;align=center;verticalAlign=middle;whiteSpace=wrap;fontFamily=Arial;fontSize=24;fontStyle=1;fontColor=#000000;',
        vertex='1', parent='1')
    ET.SubElement(title_cell, 'mxGeometry', x='80', y='8', width=str(w-160), height='60', **{'as':'geometry'})
    for key, (x,y,bw,bh,label) in nodes.items():
        ax.add_patch(Rectangle((x,y),bw,bh,facecolor='white',edgecolor='black',linewidth=1.5))
        ax.text(x+bw/2,y+bh/2,label,ha='center',va='center',fontsize=12,
                color='black',linespacing=1.3)
        cell = ET.SubElement(root,'mxCell',id=key,value=label.replace('\n','<br>'),
            style='rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#000000;fontColor=#000000;fontFamily=Arial;fontSize=16;align=center;verticalAlign=middle;',
            vertex='1',parent='1')
        ET.SubElement(cell,'mxGeometry',x=str(x),y=str(y),width=str(bw),height=str(bh),**{'as':'geometry'})
    for i,(source,target,points,label) in enumerate(edges):
        for a,b in zip(points[:-2],points[1:-1]):
            ax.plot((a[0],b[0]),(a[1],b[1]),color='black',linewidth=1.3)
        ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',
            mutation_scale=14,color='black',linewidth=1.3))
        if label:
            p=points[len(points)//2]
            ax.text(p[0]+7,p[1]-8,label,fontsize=9,color='black',
                    bbox=dict(facecolor='white',edgecolor='none',pad=1))
        cell=ET.SubElement(root,'mxCell',id=f'e{i}',value=label,
            style='edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;endArrow=block;endFill=1;strokeColor=#000000;fontColor=#000000;fontFamily=Arial;fontSize=13;',
            edge='1',parent='1',source=source,target=target)
        geo=ET.SubElement(cell,'mxGeometry',relative='1',**{'as':'geometry'})
        arr=ET.SubElement(geo,'Array',**{'as':'points'})
        for x,y in points[1:-1]: ET.SubElement(arr,'mxPoint',x=str(x),y=str(y))
    fig.savefig(OUT/f'{name}.png',bbox_inches='tight',pad_inches=.08,facecolor='white')
    fig.savefig(OUT/f'{name}.svg',bbox_inches='tight',pad_inches=.08,facecolor='white')
    plt.close(fig)
    wrapper=ET.Element('mxfile',host='app.diagrams.net',version='24.7.17')
    d=ET.SubElement(wrapper,'diagram',id=name,name=title)
    d.append(mx)
    ET.ElementTree(wrapper).write(OUT/f'{name}.drawio.xml',encoding='utf-8',xml_declaration=True)


def main():
    diagram('rtl_to_gdsii', 'Quy trình triển khai ASIC core', {
        'rtl':(60,170,170,74,'RTL'), 'syn':(290,170,170,74,'Tổng hợp'),
        'floor':(520,170,170,74,'Floorplan\nPDN'),
        'place':(750,170,170,74,'Đặt ô\nCTS'),
        'route':(980,170,170,74,'Định tuyến'),
        'sta':(290,390,170,74,'STA'), 'sign':(520,390,170,74,'DRC · LVS\nAntenna'),
        'gds':(750,390,170,74,'GDSII')}, [
        ('rtl','syn',[(230,207),(290,207)],''),
        ('syn','floor',[(460,207),(520,207)],''),
        ('floor','place',[(690,207),(750,207)],''),
        ('place','route',[(920,207),(980,207)],''),
        ('route','sta',[(1065,244),(1065,330),(375,330),(375,390)],''),
        ('sta','sign',[(460,427),(520,427)],''),
        ('sign','gds',[(690,427),(750,427)],'')])
    diagram('stop_arbitration', 'Phân phối xung STOP', {
        'stop':(480,105,240,65,'Xung STOP'),
        'alarm':(70,310,260,85,'Báo thức\nDừng chuông'),
        'timer':(470,310,260,85,'Đếm ngược\nXóa cờ / chạy / dừng'),
        'watch':(870,310,260,85,'Bấm giờ\nChạy / tạm dừng')}, [
        ('stop','alarm',[(540,170),(540,240),(200,240),(200,310)],''),
        ('stop','timer',[(600,170),(600,310)],''),
        ('stop','watch',[(660,170),(660,240),(1000,240),(1000,310)],'')],(1200,500))
    diagram('verification_workflow_bw', 'Quy trình kiểm chứng RTL', {
        'stim':(40,230,230,80,'Ca kiểm thử'),
        'dut':(350,230,230,80,'DUT\ndigital_clock_top'),
        'check':(660,230,230,80,'Đối chiếu'),
        'log':(970,230,180,80,'Kết quả'),
        'sva':(350,90,230,75,'SVA'),
        'cov':(350,390,230,75,'Bao phủ FSM'),
        'model':(660,390,230,75,'Mô hình tham chiếu\nCùng đầu vào')}, [
        ('stim','dut',[(270,270),(350,270)],''),
        ('dut','check',[(580,270),(660,270)],''),
        ('check','log',[(890,270),(970,270)],''),
        ('sva','dut',[(465,165),(465,230)],''),
        ('sva','log',[(580,127),(1050,127),(1050,230)],''),
        ('dut','cov',[(465,310),(465,390)],''),
        ('model','check',[(775,390),(775,310)],''),
        ('cov','log',[(465,465),(465,510),(1040,510),(1040,310)],'')],(1200,540))

if __name__ == '__main__': main()
