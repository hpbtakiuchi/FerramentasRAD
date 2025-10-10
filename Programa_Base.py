import wx
import os

class Tela(wx.Frame):

    def __init__ (self, parent, id=wx.ID_ANY,
                  title="Programa com imagem",
                  pos=wx.DefaultPosition, size=(800,800)):
        
        style = wx.DEFAULT_FRAME_STYLE
        name = "Tela"

        super().__init__(parent, id, title, pos,
                                   size, style, name)
        
        self.CenterOnScreen()
        self.panel = wx.Panel(self)
        
class Programa(wx.App):

    def OnInit(self):
        self.frame = Tela(parent=None)
        self.SetTopWindow(self.frame)
        self.frame.Show()
        return True

app = Programa(False)
app.MainLoop()

