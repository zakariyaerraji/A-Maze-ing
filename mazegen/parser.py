from .generator import Generat_Maze as Maze


class ParserError(Exception):
    """Raised when the configuration file is missing, malformed, or invalid."""

    pass


def parser(config_path: str) -> Maze:

    try:
        with open(config_path, 'r') as f:
            raw_lines = f.readlines()
    except FileNotFoundError:
        raise ParserError(f"Configuration file '{config_path}' not found")

    mandatory_keys: list[str] = [
        'WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT'
    ]

    # Strip blanks and comments
    data: list[str] = []
    for line in raw_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith('#'):
            data.append(stripped)

    # Allow exactly 6 mandatory keys, or 7 if SEED is also present
    if len(data) < 6:
        raise ParserError(
            f"Configuration file has only {len(data)} "
            f"{'entry' if len(data) == 1 else 'entries'}; "
            "required exactly 6: WIDTH, HEIGHT, ENTRY, "
            "EXIT, OUTPUT_FILE, PERFECT"
        )
    if len(data) > 7:
        raise ParserError(
            f"Configuration file has {len(data)} entries; "
            "required 6 (plus optional SEED)"
        )

    # Parse key=value pairs — mandatory keys must appear in exact order
    config: dict[str, str] = {}
    for i, line in enumerate(data):
        if '=' not in line:
            raise ParserError(f"Line {i + 1} is missing '=': '{line}'")
        key, _, value = line.partition('=')
        key = key.strip()
        value = value.strip()
        if not value:
            raise ParserError(f"Key '{key}' has no value")
        # Enforce correct order for the 6 mandatory keys
        if i < len(mandatory_keys) and key != mandatory_keys[i]:
            raise ParserError(
                f"Expected key '{mandatory_keys[i]}' at line {i + 1}, "
                f"got '{key}'"
            )
        config[key] = value

    try:
        width: int = int(config['WIDTH'])
        height: int = int(config['HEIGHT'])
    except ValueError:
        raise ParserError("WIDTH and HEIGHT must be integers")

    if width < 1 or height < 1:
        raise ParserError("WIDTH and HEIGHT must be positive integers (>= 1)")

    try:
        entry_parts: list[str] = config['ENTRY'].split(',')
        exit_parts: list[str] = config['EXIT'].split(',')
        if len(entry_parts) != 2 or len(exit_parts) != 2:
            raise ValueError("exactly 2 coordinates required")
        entry: list[int] = [int(v.strip()) for v in entry_parts]
        exit_: list[int] = [int(v.strip()) for v in exit_parts]
    except ValueError:
        raise ParserError(
            "ENTRY and EXIT must be two comma-separated integers, e.g. '0,0'"
        )

    output_file: str = config['OUTPUT_FILE']

    perfect_raw: str = config['PERFECT']
    if perfect_raw == 'True':
        perfect: bool = True
    elif perfect_raw == 'False':
        perfect = False
    else:
        raise ParserError("PERFECT must be exactly 'True' or 'False'")

    seed: int | None = None
    if 'SEED' in config:
        try:
            seed = int(config['SEED'])
        except ValueError:
            raise ParserError("SEED must be an integer")

    # --- Bounds validation ---
    if entry[0] < 0 or entry[0] >= width or entry[1] < 0 or entry[1] >= height:
        raise ParserError(
            f"ENTRY {entry} is outside maze bounds "
            f"(valid range: 0–{width - 1}, 0–{height - 1})"
        )
    if exit_[0] < 0 or exit_[0] >= width or exit_[1] < 0 or exit_[1] >= height:
        raise ParserError(
            f"EXIT {exit_} is outside maze bounds "
            f"(valid range: 0–{width - 1}, 0–{height - 1})"
        )
    if entry == exit_:
        raise ParserError("ENTRY and EXIT must be different cells")

    # --- Size warning for '42' pattern ---
    if width < 9 or height < 7:
        print(
            "Warning: maze is too small to display the '42' pattern "
            f"(minimum 9×7, got {width}×{height})"
        )

    # --- Build and carve ---
    maze: Maze = Maze(width, height, entry, exit_, perfect, seed)
    maze.carve()
    maze.output_file = output_file

    # Validate that entry/exit don't land on '42' cells
    if maze.check_for_42(entry[0], entry[1]):
        raise ParserError(
            f"ENTRY {entry} overlaps with the '42' pattern "
            "— choose another cell"
        )
    if maze.check_for_42(exit_[0], exit_[1]):
        raise ParserError(
            f"EXIT {exit_} overlaps with the '42' pattern "
            "— choose another cell"
        )

    return maze
