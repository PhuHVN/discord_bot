from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ScaffoldTests(unittest.TestCase):
    def test_expected_scaffold_files_exist(self):
        for relative_path in [
            "main.py",
            ".env.example",
            "requirements.txt",
            ".gitignore",
            "README.md",
            "cogs/__init__.py",
            "cogs/general.py",
        ]:
            self.assertTrue((ROOT / relative_path).is_file(), f"Missing {relative_path}")

    def test_main_py_loads_cogs_and_syncs_slash_commands(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")

        compile(source, str(ROOT / "main.py"), "exec")
        self.assertIn("commands.Bot", source)
        self.assertIn('command_prefix="!"', source)
        self.assertIn("DISCORD_TOKEN", source)
        self.assertIn("COGS_DIR", source)
        self.assertIn("await bot.load_extension", source)
        self.assertIn("self.tree.sync", source)
        self.assertNotIn("@bot.tree.command", source)

    def test_general_cog_contains_slash_commands(self):
        source = (ROOT / "cogs" / "general.py").read_text(encoding="utf-8")

        compile(source, str(ROOT / "cogs" / "general.py"), "exec")
        self.assertIn("class General", source)
        self.assertIn("commands.Cog", source)
        self.assertIn('@app_commands.command(name="ping"', source)
        self.assertIn('@app_commands.command(name="hello"', source)
        self.assertIn('@app_commands.command(name="commands"', source)
        self.assertIn("Pong slash", source)
        self.assertIn("Hello!", source)
        self.assertIn("async def setup", source)
        self.assertIn("await bot.add_cog", source)

    def test_readme_documents_cog_extension_point(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("`/hello`", source)
        self.assertIn("cogs/general.py", source)
        self.assertIn("async def setup(bot)", source)


if __name__ == "__main__":
    unittest.main()
