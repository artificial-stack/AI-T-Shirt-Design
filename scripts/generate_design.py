#!/usr/bin/env python3
"""
AI T-Shirt Design Generator
A Python script to help generate, organize, and manage Christmas T-shirt designs using AI tools.

Features:
- Generate design prompts for various AI platforms
- Organize and categorize designs
- Create design variations
- Export designs in various formats
- Manage color palettes and themes
"""

import os
import json
import random
import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import argparse
import textwrap


class ChristmasDesignGenerator:
    """Main class for generating Christmas T-shirt designs."""
    
    def __init__(self, base_dir: str = "."):
        """Initialize the design generator."""
        self.base_dir = Path(base_dir)
        self.designs_dir = self.base_dir / "designs" / "christmas"
        self.prompts_dir = self.base_dir / "prompts"
        self.assets_dir = self.base_dir / "assets"
        
        # Ensure directories exist
        self._ensure_directories()
        
        # Load design data
        self.design_categories = [
            "classic", "modern", "funny", "minimalist", "religious", "winter"
        ]
        
        self.color_palettes = self._load_color_palettes()
        self.design_elements = self._load_design_elements()
    
    def _ensure_directories(self):
        """Create necessary directories if they don't exist."""
        directories = [
            self.designs_dir,
            self.prompts_dir,
            self.assets_dir,
            self.designs_dir / "classic",
            self.designs_dir / "modern", 
            self.designs_dir / "funny",
            self.designs_dir / "minimalist",
            self.designs_dir / "religious",
            self.designs_dir / "winter",
            self.prompts_dir / "midjourney",
            self.prompts_dir / "dalle",
            self.prompts_dir / "stable_diffusion",
            self.assets_dir / "color-palettes",
            self.assets_dir / "fonts",
            self.assets_dir / "mockups"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    def _load_color_palettes(self) -> Dict:
        """Load color palettes from the color palettes file."""
        color_file = self.assets_dir / "color-palettes" / "christmas_colors.json"
        
        # Default palettes
        default_palettes = {
            "traditional": {
                "primary": ["#006400", "#DC143C"],
                "secondary": ["#FFD700"],
                "background": ["#FFFFFF", "#000000"],
                "description": "Classic Christmas colors: deep green and crimson red with gold accents"
            },
            "winter_wonderland": {
                "primary": ["#ADD8E6", "#C0C0C0", "#FFFFFF"],
                "secondary": ["#000080"],
                "background": ["#FFFFFF", "#000080"],
                "description": "Cool, icy colors for a snowy Christmas atmosphere"
            },
            "modern": {
                "primary": ["#50C878", "#9B111E"],
                "secondary": ["#B76E79"],
                "background": ["#FFFDD0"],
                "description": "Contemporary Christmas colors with a sophisticated twist"
            }
        }
        
        # Try to load from file
        if color_file.exists():
            try:
                with open(color_file, 'r') as f:
                    return json.load(f)
            except:
                return default_palettes
        
        # Save default palettes
        with open(color_file, 'w') as f:
            json.dump(default_palettes, f, indent=2)
        
        return default_palettes
    
    def _load_design_elements(self) -> Dict:
        """Load design elements database."""
        return {
            "trees": [
                "traditional pine tree", "minimalist triangle tree", 
                "geometric tree", "snow-covered tree", "cartoon tree",
                "3D tree", "line art tree", "watercolor tree"
            ],
            "santa": [
                "santa face", "full santa", "santa silhouette", 
                "santa hat", "santa's sleigh", "santa with presents"
            ],
            "snowflakes": [
                "intricate snowflake", "geometric snowflake", 
                "simple snowflake", "3D snowflake", "snowflake pattern"
            ],
            "reindeer": [
                "reindeer head", "full reindeer", "reindeer silhouette",
                "cartoon reindeer", "realistic reindeer", "reindeer with antlers"
            ],
            "lights": [
                "string lights", "christmas lights", "glowing lights",
                "abstract lights", "bokeh lights", "fairy lights"
            ],
            "text": [
                "Merry Christmas", "Ho Ho Ho!", "Santa Claus", 
                "Christmas Tree", "Let it Snow", "Joy to the World",
                "All I Want for Christmas", "Naughty or Nice",
                "Santa's Little Helper", "Believe"
            ],
            "patterns": [
                "ugly sweater pattern", "candy cane stripes", 
                "gingerbread pattern", "holly pattern", 
                "present pattern", "star pattern"
            ]
        }
    
    def generate_midjourney_prompt(
        self, 
        design_type: str = "tree",
        style: str = "traditional",
        colors: Optional[List[str]] = None,
        aspect_ratio: str = "1:1",
        chaos: int = 40,
        include_text: bool = False
    ) -> str:
        """Generate a MidJourney prompt for Christmas T-shirt design."""
        
        # Select design elements
        if design_type in self.design_elements:
            element = random.choice(self.design_elements[design_type])
        else:
            element = design_type
        
        # Select color palette
        if colors is None:
            palette_name = random.choice(list(self.color_palettes.keys()))
            colors = self.color_palettes[palette_name]["primary"] + \
                    self.color_palettes[palette_name]["secondary"]
        
        # Color description
        color_desc = self._describe_colors(colors)
        
        # Style description
        style_desc = self._describe_style(style)
        
        # Text element
        text_element = ""
        if include_text:
            text_options = self.design_elements["text"]
            selected_text = random.choice(text_options)
            text_element = f", with \"{selected_text}\" text in festive typography"
        
        # Build the prompt
        prompt = f"""--v 6 --ar {aspect_ratio} --style raw
A beautiful {element} design, {style_desc}, {color_desc}, festive Christmas theme, 
high detail, professional t-shirt design, centered composition{text_element}, 
white background --quality 2 --chaos {chaos}"""
        
        return prompt
    
    def generate_dalle_prompt(
        self,
        design_type: str = "tree",
        style: str = "traditional",
        colors: Optional[List[str]] = None,
        placement: str = "centered",
        include_text: bool = False
    ) -> str:
        """Generate a DALL-E prompt for Christmas T-shirt design."""
        
        # Select design elements
        if design_type in self.design_elements:
            element = random.choice(self.design_elements[design_type])
        else:
            element = design_type
        
        # Select color palette
        if colors is None:
            palette_name = random.choice(list(self.color_palettes.keys()))
            colors = self.color_palettes[palette_name]["primary"] + \
                    self.color_palettes[palette_name]["secondary"]
        
        # Color description
        color_desc = self._describe_colors(colors, format="descriptive")
        
        # Style description
        style_desc = self._describe_style(style)
        
        # Text element
        text_element = ""
        if include_text:
            text_options = self.design_elements["text"]
            selected_text = random.choice(text_options)
            text_element = f" with \"{selected_text}\" text in festive typography"
        
        # Build the prompt
        prompt = f"""Create a professional t-shirt design featuring a {element}. 
The design should be {style_desc} with {color_desc}. 
It should be {placement} and suitable for printing on a t-shirt{text_element}. 
Make it high detail, festive, and appealing for Christmas wear."""
        
        return prompt
    
    def _describe_colors(self, colors: List[str], format: str = "simple") -> str:
        """Describe colors in a natural language format."""
        color_names = []
        
        # Map hex codes to color names
        color_map = {
            "#006400": "deep green",
            "#DC143C": "crimson red", 
            "#FFD700": "gold",
            "#FFFFFF": "white",
            "#000000": "black",
            "#ADD8E6": "ice blue",
            "#C0C0C0": "silver",
            "#000080": "navy blue",
            "#50C878": "emerald green",
            "#9B111E": "ruby red",
            "#B76E79": "rose gold",
            "#FFFDD0": "cream",
            "#8B0000": "dark red",
            "#228B22": "forest green",
            "#DAA520": "antique gold",
            "#FF1E1E": "candy red",
            "#98FF98": "mint green",
            "#FFB6C1": "pink"
        }
        
        for color in colors:
            if color in color_map:
                color_names.append(color_map[color])
            else:
                # Try to guess the color name
                if color.startswith("#FF"):
                    color_names.append("bright red")
                elif color.startswith("#00FF"):
                    color_names.append("bright green")
                elif color.startswith("#0000FF"):
                    color_names.append("bright blue")
                else:
                    color_names.append(f"color {color}")
        
        if format == "simple":
            if len(color_names) == 1:
                return color_names[0]
            elif len(color_names) == 2:
                return f"{color_names[0]} and {color_names[1]}"
            else:
                return f"{', '.join(color_names[:-1])}, and {color_names[-1]}"
        else:  # descriptive
            if len(color_names) == 1:
                return f"{color_names[0]} colors"
            else:
                return f"a color scheme of {', '.join(color_names)}"
    
    def _describe_style(self, style: str) -> str:
        """Describe the design style."""
        style_descriptions = {
            "traditional": "traditional Christmas style with classic elements",
            "modern": "modern and contemporary style",
            "minimalist": "minimalist and clean design",
            "cartoon": "cartoon style with playful elements",
            "realistic": "realistic and detailed",
            "watercolor": "watercolor style with soft edges",
            "geometric": "geometric style with clean lines",
            "abstract": "abstract and artistic",
            "vintage": "vintage style with retro elements",
            "3d": "3D style with depth and shadows",
            "line_art": "line art style with simple outlines",
            "ugly_sweater": "busy and colorful ugly sweater style"
        }
        
        return style_descriptions.get(style, f"{style} style")
    
    def generate_random_design(self, platform: str = "midjourney") -> Dict:
        """Generate a completely random Christmas T-shirt design."""
        
        # Random design type
        design_types = list(self.design_elements.keys())
        design_type = random.choice(design_types)
        
        # Random style
        styles = ["traditional", "modern", "minimalist", "cartoon", "realistic", 
                 "watercolor", "geometric", "abstract", "vintage", "3d", "line_art"]
        style = random.choice(styles)
        
        # Random colors
        palette_name = random.choice(list(self.color_palettes.keys()))
        colors = self.color_palettes[palette_name]["primary"] + \
                self.color_palettes[palette_name]["secondary"]
        
        # Random aspect ratio
        aspect_ratios = ["1:1", "16:9", "9:16", "3:4", "4:3"]
        aspect_ratio = random.choice(aspect_ratios)
        
        # Random chaos (for MidJourney)
        chaos = random.choice([20, 30, 40, 50, 60, 70, 80])
        
        # Random placement
        placements = ["centered", "full front print", "left chest print", 
                     "right chest print", "full back print", "sleeve print"]
        placement = random.choice(placements)
        
        # Generate the prompt
        if platform == "midjourney":
            prompt = self.generate_midjourney_prompt(
                design_type=design_type,
                style=style,
                colors=colors,
                aspect_ratio=aspect_ratio,
                chaos=chaos,
                include_text=random.choice([True, False])
            )
        elif platform == "dalle":
            prompt = self.generate_dalle_prompt(
                design_type=design_type,
                style=style,
                colors=colors,
                placement=placement,
                include_text=random.choice([True, False])
            )
        else:
            prompt = f"Generate a {style} Christmas {design_type} design for a t-shirt."
        
        return {
            "design_type": design_type,
            "style": style,
            "colors": colors,
            "palette": palette_name,
            "aspect_ratio": aspect_ratio,
            "chaos": chaos,
            "placement": placement,
            "platform": platform,
            "prompt": prompt,
            "timestamp": datetime.datetime.now().isoformat()
        }
    
    def generate_design_variations(
        self, 
        base_design: Dict, 
        count: int = 3
    ) -> List[Dict]:
        """Generate multiple variations of a base design."""
        variations = []
        
        for i in range(count):
            # Create a variation by changing some parameters
            variation = base_design.copy()
            
            # Randomly change some aspects
            if random.choice([True, False]):
                variation["style"] = random.choice([
                    "traditional", "modern", "minimalist", "cartoon", 
                    "realistic", "watercolor", "geometric", "abstract"
                ])
            
            if random.choice([True, False]):
                palette_name = random.choice(list(self.color_palettes.keys()))
                variation["colors"] = self.color_palettes[palette_name]["primary"] + \
                                     self.color_palettes[palette_name]["secondary"]
                variation["palette"] = palette_name
            
            if random.choice([True, False]):
                variation["aspect_ratio"] = random.choice(["1:1", "16:9", "3:4"])
            
            if random.choice([True, False]):
                variation["chaos"] = random.choice([20, 30, 40, 50, 60, 70])
            
            # Generate the prompt
            if variation["platform"] == "midjourney":
                variation["prompt"] = self.generate_midjourney_prompt(
                    design_type=variation["design_type"],
                    style=variation["style"],
                    colors=variation["colors"],
                    aspect_ratio=variation["aspect_ratio"],
                    chaos=variation["chaos"],
                    include_text=random.choice([True, False])
                )
            elif variation["platform"] == "dalle":
                variation["prompt"] = self.generate_dalle_prompt(
                    design_type=variation["design_type"],
                    style=variation["style"],
                    colors=variation["colors"],
                    placement=variation["placement"],
                    include_text=random.choice([True, False])
                )
            
            variation["timestamp"] = datetime.datetime.now().isoformat()
            variations.append(variation)
        
        return variations
    
    def save_design(self, design: Dict, filename: Optional[str] = None) -> Path:
        """Save a design to a file."""
        if filename is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"christmas_design_{timestamp}.json"
        
        # Create designs directory if it doesn't exist
        designs_output_dir = self.base_dir / "generated_designs"
        designs_output_dir.mkdir(parents=True, exist_ok=True)
        
        filepath = designs_output_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(design, f, indent=2)
        
        return filepath
    
    def save_designs(self, designs: List[Dict], category: str = "random") -> List[Path]:
        """Save multiple designs to files."""
        paths = []
        designs_output_dir = self.base_dir / "generated_designs" / category
        designs_output_dir.mkdir(parents=True, exist_ok=True)
        
        for i, design in enumerate(designs):
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{category}_design_{timestamp}_{i}.json"
            filepath = designs_output_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(design, f, indent=2)
            
            paths.append(filepath)
        
        return paths
    
    def export_prompts(self, designs: List[Dict], filename: str = "prompts.txt") -> Path:
        """Export prompts from designs to a text file."""
        prompts_output_dir = self.base_dir / "generated_prompts"
        prompts_output_dir.mkdir(parents=True, exist_ok=True)
        
        filepath = prompts_output_dir / filename
        
        with open(filepath, 'w') as f:
            f.write("AI T-Shirt Design Prompts\n")
            f.write("=" * 50 + "\n\n")
            
            for i, design in enumerate(designs, 1):
                f.write(f"Design {i}\n")
                f.write("-" * 20 + "\n")
                f.write(f"Type: {design.get('design_type', 'N/A')}\n")
                f.write(f"Style: {design.get('style', 'N/A')}\n")
                f.write(f"Colors: {', '.join(design.get('colors', []))}\n")
                f.write(f"Platform: {design.get('platform', 'N/A')}\n")
                f.write(f"Aspect Ratio: {design.get('aspect_ratio', 'N/A')}\n")
                f.write(f"Placement: {design.get('placement', 'N/A')}\n")
                f.write(f"\nPrompt:\n{design.get('prompt', 'N/A')}\n\n")
                f.write("\n")
        
        return filepath
    
    def list_color_palettes(self) -> Dict:
        """List all available color palettes."""
        return self.color_palettes
    
    def get_palette_details(self, palette_name: str) -> Optional[Dict]:
        """Get details for a specific color palette."""
        return self.color_palettes.get(palette_name)
    
    def add_color_palette(
        self, 
        name: str, 
        primary: List[str], 
        secondary: List[str], 
        background: List[str], 
        description: str = ""
    ) -> bool:
        """Add a new color palette."""
        if name in self.color_palettes:
            return False  # Palette already exists
        
        self.color_palettes[name] = {
            "primary": primary,
            "secondary": secondary,
            "background": background,
            "description": description
        }
        
        # Save to file
        color_file = self.assets_dir / "color-palettes" / "christmas_colors.json"
        with open(color_file, 'w') as f:
            json.dump(self.color_palettes, f, indent=2)
        
        return True


def main():
    """Main function for command-line usage."""
    parser = argparse.ArgumentParser(
        description="AI Christmas T-Shirt Design Generator"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate a new design')
    generate_parser.add_argument('--platform', choices=['midjourney', 'dalle'], 
                                  default='midjourney', help='AI platform')
    generate_parser.add_argument('--type', default='random', 
                                  help='Design type (tree, santa, snowflake, etc.)')
    generate_parser.add_argument('--style', default='random', 
                                  help='Design style (traditional, modern, etc.)')
    generate_parser.add_argument('--count', type=int, default=1, 
                                  help='Number of designs to generate')
    generate_parser.add_argument('--output', help='Output filename')
    
    # Palette command
    palette_parser = subparsers.add_parser('palette', help='Manage color palettes')
    palette_parser.add_argument('--list', action='store_true', help='List all palettes')
    palette_parser.add_argument('--details', help='Get details for a specific palette')
    
    # Variations command
    variations_parser = subparsers.add_parser('variations', help='Generate design variations')
    variations_parser.add_argument('--file', help='Design file to create variations from')
    variations_parser.add_argument('--count', type=int, default=3, help='Number of variations')
    
    args = parser.parse_args()
    
    generator = ChristmasDesignGenerator()
    
    if args.command == 'generate':
        designs = []
        for _ in range(args.count):
            if args.type == 'random':
                design_type = random.choice(list(generator.design_elements.keys()))
            else:
                design_type = args.type
            
            if args.style == 'random':
                style = random.choice(["traditional", "modern", "minimalist", "cartoon", 
                                      "realistic", "watercolor", "geometric"])
            else:
                style = args.style
            
            design = generator.generate_random_design(platform=args.platform)
            design['design_type'] = design_type
            design['style'] = style
            
            if args.platform == 'midjourney':
                design['prompt'] = generator.generate_midjourney_prompt(
                    design_type=design_type,
                    style=style,
                    aspect_ratio=design.get('aspect_ratio', '1:1'),
                    chaos=design.get('chaos', 40)
                )
            else:
                design['prompt'] = generator.generate_dalle_prompt(
                    design_type=design_type,
                    style=style,
                    placement=design.get('placement', 'centered')
                )
            
            designs.append(design)
        
        if args.output:
            if args.count == 1:
                generator.save_design(designs[0], args.output)
                print(f"Design saved to {args.output}")
            else:
                paths = generator.save_designs(designs, "generated")
                print(f"{len(paths)} designs saved to generated/ directory")
        else:
            for i, design in enumerate(designs, 1):
                print(f"\nDesign {i}:")
                print("-" * 40)
                print(f"Type: {design['design_type']}")
                print(f"Style: {design['style']}")
                print(f"Colors: {', '.join(design['colors'])}")
                print(f"Platform: {design['platform']}")
                print(f"\nPrompt:\n{design['prompt']}")
        
        # Also export prompts
        if args.count > 1:
            prompt_file = generator.export_prompts(designs)
            print(f"\nPrompts exported to {prompt_file}")
    
    elif args.command == 'palette':
        if args.list:
            palettes = generator.list_color_palettes()
            print("Available Color Palettes:")
            print("=" * 40)
            for name, palette in palettes.items():
                print(f"\n{name}:")
                print(f"  Description: {palette.get('description', 'N/A')}")
                print(f"  Primary: {', '.join(palette.get('primary', []))}")
                print(f"  Secondary: {', '.join(palette.get('secondary', []))}")
                print(f"  Background: {', '.join(palette.get('background', []))}")
        elif args.details:
            palette = generator.get_palette_details(args.details)
            if palette:
                print(f"Palette: {args.details}")
                print("=" * 40)
                for key, value in palette.items():
                    if isinstance(value, list):
                        print(f"{key.capitalize()}: {', '.join(value)}")
                    else:
                        print(f"{key.capitalize()}: {value}")
            else:
                print(f"Palette '{args.details}' not found.")
        else:
            parser.print_help()
    
    elif args.command == 'variations':
        if not args.file:
            print("Please specify a design file with --file")
            return
        
        try:
            with open(args.file, 'r') as f:
                base_design = json.load(f)
            
            variations = generator.generate_design_variations(base_design, args.count)
            
            # Save variations
            paths = generator.save_designs(variations, "variations")
            print(f"Generated {len(variations)} variations from {args.file}")
            print(f"Variations saved to: {', '.join(str(p) for p in paths)}")
            
            # Export prompts
            prompt_file = generator.export_prompts(variations, "variations_prompts.txt")
            print(f"Prompts exported to {prompt_file}")
            
        except FileNotFoundError:
            print(f"File {args.file} not found.")
        except json.JSONDecodeError:
            print(f"File {args.file} is not a valid JSON file.")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()