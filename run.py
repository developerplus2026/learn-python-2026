from array import array
from statistics import mean, median, mode
import asyncio

from textual.app import App, ComposeResult
from textual.widgets import Static, Input, Button, Select
from textual.containers import Vertical
from rich.text import Text


LOGO = """
 $$$$$$\  $$\   $$\ $$\   $$\       $$\      $$\  $$$$$$\   $$$$$$\  $$\   $$\ $$$$$$\ $$\   $$\ $$$$$$$$\ 
$$  __$$\ $$ | $$  |$$ |  $$ |      $$$\    $$$ |$$  __$$\ $$  __$$\ $$ |  $$ |\_$$  _|$$$\  $$ |$$  _____|
$$ /  $$ |$$ |$$  / \$$\ $$  |      $$$$\  $$$$ |$$ /  $$ |$$ /  \__|$$ |  $$ |  $$ |  $$$$\ $$ |$$ |      
$$ |  $$ |$$$$$  /   \$$$$  /       $$\$$\$$ $$ |$$$$$$$$ |$$ |      $$$$$$$$ |  $$ |  $$ $$\$$ |$$$$$\    
$$ |  $$ |$$  $$<    $$  $$<        $$ \$$$  $$ |$$  __$$ |$$ |      $$  __$$ |  $$ |  $$ \$$$$ |$$  __|   
$$ |  $$ |$$ |\$$\  $$  /\$$\       $$ |\$  /$$ |$$ |  $$ |$$ |  $$\ $$ |  $$ |  $$ |  $$ |\$$$ |$$ |      
 $$$$$$  |$$ | \$$\ $$ /  $$ |      $$ | \_/ $$ |$$ |  $$ |\$$$$$$  |$$ |  $$ |$$$$$$\ $$ | \$$ |$$$$$$$$\ 
 \______/ \__|  \__|\__|  \__|      \__|     \__|\__|  \__| \______/ \__|  \__|\______|\__|  \__|\________|
"""


class StatsApp(App):

    CSS = """
    Screen {
        align: center middle;
    }

    .box {
        width: 120;
        border: round cyan;
        padding: 1 2;
    }

    Input {
        text-align: right;
    }

    Select {
        margin-top: 1;
    }

    Button {
        margin-top: 1;
    }
    """

    async def on_mount(self):
        self.logo.update(Text(LOGO, "bold cyan"))
        await asyncio.sleep(0.6)
        self.input.focus()

    def compose(self) -> ComposeResult:
        self.logo = Static()
        self.input = Input(placeholder="VD: 1 2 3 4 5")

        self.select = Select(
            options=[
                ("Tất cả thống kê", "all"),
                ("Mean / Median / Mode", "stats"),
                ("Tổng chẵn / lẻ", "sum"),
            ],
            value="all",
        )

        self.output = Static()

        yield Vertical(
            self.logo,
            Static("THỐNG KÊ DỮ LIỆU", classes="title"),
            self.input,
            self.select,
            Button("TÍNH TOÁN (Enter)", id="calc"),
            self.output,
            classes="box",
        )

    def on_input_submitted(self, event: Input.Submitted):
        self.calculate()

    def on_button_pressed(self, event: Button.Pressed):
        self.calculate()

    def calculate(self):
        try:
            nums = array("i", map(int, self.input.value.split()))
            if not nums:
                raise ValueError("Danh sách rỗng")

            b = sorted(nums)
            choice = self.select.value

            result = Text()

            if choice in ("all", "stats"):
                result.append(f"Danh sách: {b}\n", "cyan")
                result.append(f"Mean: {mean(b)}\n", "blue")
                result.append(f"Median: {median(b)}\n", "magenta")
                result.append(f"Mode: {mode(b)}\n", "yellow")

            if choice in ("all", "sum"):
                result.append(f"Tổng lẻ: {sum(i for i in nums if i % 2)}\n", "red bold")
                result.append(
                    f"Tổng chẵn: {sum(i for i in nums if i % 2 == 0)}", "green bold"
                )

            self.output.update(result)

        except Exception as e:
            self.output.update(Text(f"Lỗi: {e}", "bold red"))


if __name__ == "__main__":
    StatsApp().run()
