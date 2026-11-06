import os
import sys
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.properties import NumericProperty, BooleanProperty
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.animation import Animation
from kivy.metrics import dp
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.slider import MDSlider
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.icon_definitions import md_icons
import random
import math

from android_audio_bridge import AudioEngine

KV = '''
<NeonButton@MDRaisedButton>:
    md_bg_color: 0, 0, 0, 1
    text_color: 0, 240/255, 1, 1
    font_size: "16sp"
    bold: True
    radius: [dp(12)]
    elevation: 8

<NeonSlider@MDSlider>:
    track_color: 0.1, 0.1, 0.1, 1
    track_color_active: 0, 240/255, 1, 1
    thumb_color: 0, 240/255, 1, 1
    thumb_radius: dp(10)
    hint: False
    value_track: True
    value_track_color: 0, 240/255, 1, 0.3

<NeonLabel@MDLabel>:
    theme_text_color: "Custom"
    text_color: 0, 240/255, 1, 1
    font_style: "H6"
    bold: True

<VisualizerWidget@Widget>:
    canvas:
        Color:
            rgba: 0, 240/255, 1, 0.8
        Rectangle:
            pos: self.pos
            size: self.size

<ControlCard@MDCard>:
    orientation: "vertical"
    padding: dp(16)
    spacing: dp(12)
    radius: [dp(16)]
    elevation: 12
    md_bg_color: 0.05, 0.05, 0.05, 0.95
    size_hint_y: None
    height: dp(140)

<MainScreen>:
    md_bg_color: 0.05, 0.05, 0.05, 1
    
    MDBoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(16)
        
        # Header
        MDBoxLayout:
            orientation: "horizontal"
            size_hint_y: None
            height: dp(60)
            spacing: dp(16)
            
            MDIconButton:
                icon: "alpha-x-circle"
                theme_text_color: "Custom"
                text_color: 1, 161/255, 1, 1
                font_size: "36sp"
                on_release: app.toggle_master()
            
            MDBoxLayout:
                orientation: "vertical"
                MDLabel:
                    id: title_label
                    text: "XENON"
                    font_style: "H4"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 0, 240/255, 1, 1
                MDLabel:
                    text: "SPACE AUDIO ENGINE"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 161/255, 0, 1, 0.8
        
        # Visualizer
        MDCard:
            id: visualizer_card
            size_hint_y: None
            height: dp(180)
            radius: [dp(20)]
            elevation: 16
            md_bg_color: 0.03, 0.03, 0.03, 1
            padding: dp(12)
            
            Widget:
                id: visualizer_widget
        
        # Master Toggle
        NeonButton:
            id: master_button
            text: "ACTIVATE XENON ENGINE"
            size_hint_y: None
            height: dp(56)
            on_release: app.toggle_master()
        
        # Controls Grid
        MDGridLayout:
            cols: 2
            spacing: dp(12)
            adaptive_height: True
            row_default_height: dp(140)
            row_force_default: True
            
            ControlCard:
                MDLabel:
                    text: "NEBULA ECHO"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 0, 240/255, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: nebula_slider
                    min: 0
                    max: 100
                    value: 0
                    on_value: app.on_nebula_change(args[1])
                MDLabel:
                    id: nebula_value
                    text: "0%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 0, 240/255, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
            
            ControlCard:
                MDLabel:
                    text: "BLACK HOLE BASS"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 161/255, 0, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: bass_slider
                    min: 0
                    max: 100
                    value: 0
                    on_value: app.on_bass_change(args[1])
                MDLabel:
                    id: bass_value
                    text: "0%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 161/255, 0, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
            
            ControlCard:
                MDLabel:
                    text: "VOID 3D SPATIAL"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 0, 240/255, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: spatial_slider
                    min: 0
                    max: 100
                    value: 0
                    on_value: app.on_spatial_change(args[1])
                MDLabel:
                    id: spatial_value
                    text: "0%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 0, 240/255, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
            
            ControlCard:
                MDLabel:
                    text: "COSMIC AIR"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 161/255, 0, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: air_slider
                    min: 0
                    max: 100
                    value: 0
                    on_value: app.on_air_change(args[1])
                MDLabel:
                    id: air_value
                    text: "0%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 161/255, 0, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
            
            ControlCard:
                MDLabel:
                    text: "XENON OVERDRIVE"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: overdrive_slider
                    min: 0
                    max: 100
                    value: 0
                    on_value: app.on_overdrive_change(args[1])
                MDLabel:
                    id: overdrive_value
                    text: "0%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
            
            ControlCard:
                MDLabel:
                    text: "MASTER INTENSITY"
                    font_style: "H6"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 1, 161/255, 1, 1
                    size_hint_y: None
                    height: dp(28)
                NeonSlider:
                    id: master_slider
                    min: 0
                    max: 100
                    value: 50
                    on_value: app.on_master_change(args[1])
                MDLabel:
                    id: master_value
                    text: "50%"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: 1, 161/255, 1, 0.6
                    size_hint_y: None
                    height: dp(20)
'''

class VisualizerWidget(MDRelativeLayout):
    bars = []
    bar_count = 16
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_bars()
        Clock.schedule_interval(self.animate_bars, 1/30)
    
    def build_bars(self):
        self.bars = []
        bar_width = dp(6)
        spacing = dp(4)
        total_width = self.bar_count * bar_width + (self.bar_count - 1) * spacing
        start_x = (self.width - total_width) / 2 if self.width > total_width else 0
        
        with self.canvas:
            for i in range(self.bar_count):
                Color(0, 240/255, 1, 0.9)
                x = start_x + i * (bar_width + spacing)
                rect = RoundedRectangle(
                    pos=(x, dp(10)),
                    size=(bar_width, dp(20)),
                    radius=[dp(3)]
                )
                self.bars.append({
                    'rect': rect,
                    'base_height': dp(20),
                    'target_height': dp(20),
                    'x': x
                })
    
    def animate_bars(self, dt):
        if not hasattr(self, 'bars') or not self.bars:
            return
        
        for i, bar in enumerate(self.bars):
            if random.random() < 0.3:
                bar['target_height'] = dp(random.uniform(15, 140))
            
            current_h = bar['rect'].size[1]
            target_h = bar['target_height']
            new_h = current_h + (target_h - current_h) * 0.3
            bar['rect'].size = (bar['rect'].size[0], max(dp(10), new_h))
            bar['rect'].pos = (bar['x'], dp(10) + (dp(160) - new_h))
            
            intensity = (new_h - dp(10)) / dp(150)
            r = intensity * 0.5
            g = 1.0
            b = 1.0 - intensity * 0.5
            bar['rect'].get_group('')[0].rgba = (r, g, b, 0.9)


class MainScreen(MDScreen):
    pass


class XenonApp(MDApp):
    audio_engine = None
    master_active = BooleanProperty(False)
    master_intensity = NumericProperty(50)
    
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Teal"
        self.theme_cls.accent_palette = "DeepPurple"
        
        Builder.load_string(KV)
        screen = MainScreen()
        
        self.audio_engine = AudioEngine()
        
        Clock.schedule_once(lambda dt: self.setup_visualizer(), 0.5)
        
        return screen
    
    def setup_visualizer(self):
        pass
    
    def toggle_master(self):
        self.master_active = not self.master_active
        button = self.root.ids.master_button
        
        if self.master_active:
            button.text = "DEACTIVATE XENON ENGINE"
            button.md_bg_color = (161/255, 0, 1, 1)
            self.audio_engine.activate_all()
            self.apply_all_effects()
        else:
            button.text = "ACTIVATE XENON ENGINE"
            button.md_bg_color = (0, 0, 0, 1)
            self.audio_engine.deactivate_all()
            self.reset_all_sliders()
    
    def apply_all_effects(self):
        intensity = self.master_intensity / 100.0
        
        self.audio_engine.set_nebula_echo(intensity * self.root.ids.nebula_slider.value / 100.0)
        self.audio_engine.set_black_hole_bass(intensity * self.root.ids.bass_slider.value / 100.0)
        self.audio_engine.set_void_spatial(intensity * self.root.ids.spatial_slider.value / 100.0)
        self.audio_engine.set_cosmic_air(intensity * self.root.ids.air_slider.value / 100.0)
        self.audio_engine.set_xenon_overdrive(intensity * self.root.ids.overdrive_slider.value / 100.0)
    
    def reset_all_sliders(self):
        for slider_id in ['nebula_slider', 'bass_slider', 'spatial_slider', 'air_slider', 'overdrive_slider']:
            self.root.ids[slider_id].value = 0
            self.update_value_label(slider_id, 0)
    
    def update_value_label(self, slider_id, value):
        label_map = {
            'nebula_slider': 'nebula_value',
            'bass_slider': 'bass_value',
            'spatial_slider': 'spatial_value',
            'air_slider': 'air_value',
            'overdrive_slider': 'overdrive_value',
            'master_slider': 'master_value'
        }
        if slider_id in label_map:
            self.root.ids[label_map[slider_id]].text = f"{int(value)}%"
    
    def on_nebula_change(self, value):
        self.update_value_label('nebula_slider', value)
        if self.master_active:
            self.audio_engine.set_nebula_echo(self.master_intensity / 100.0 * value / 100.0)
    
    def on_bass_change(self, value):
        self.update_value_label('bass_slider', value)
        if self.master_active:
            self.audio_engine.set_black_hole_bass(self.master_intensity / 100.0 * value / 100.0)
    
    def on_spatial_change(self, value):
        self.update_value_label('spatial_slider', value)
        if self.master_active:
            self.audio_engine.set_void_spatial(self.master_intensity / 100.0 * value / 100.0)
    
    def on_air_change(self, value):
        self.update_value_label('air_slider', value)
        if self.master_active:
            self.audio_engine.set_cosmic_air(self.master_intensity / 100.0 * value / 100.0)
    
    def on_overdrive_change(self, value):
        self.update_value_label('overdrive_slider', value)
        if self.master_active:
            self.audio_engine.set_xenon_overdrive(self.master_intensity / 100.0 * value / 100.0)
    
    def on_master_change(self, value):
        self.master_intensity = value
        self.update_value_label('master_slider', value)
        if self.master_active:
            self.apply_all_effects()
    
    def on_pause(self):
        if self.audio_engine:
            self.audio_engine.on_pause()
        return True
    
    def on_stop(self):
        if self.audio_engine:
            self.audio_engine.on_stop()
        return True


if __name__ == '__main__':
    XenonApp().run()