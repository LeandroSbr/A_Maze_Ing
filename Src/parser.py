import sys
from typing import Dict

from mazegen.configs import Configs
from errors_printer import ErrorsPrinter

MANDATORY_KEYS = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
    "LOGO_START_POINT_X",
    "LOGO_START_POINT_Y",
    "LOGO_SPECIAL_TOKEN",
    "USE_ASCII"
}


class Parser:
    def parse_configs(self, file_path: str) -> Configs:
        """Parse the configuration file and return a Configs dataclass
        instance.
        The function reads the file, extracts key-value pairs,
        validates the presence of mandatory keys, and constructs a Configs
        object with the parsed values.
        All semantic validation (dimensions, logo placement, entry/exit
        positions) is performed by :class:`~mazegen.configs.Configs` itself
        in its ``__post_init__``.
        Args:
            file_path (str): The path to the configuration file.
        Returns:
            Configs: An instance of the Configs dataclass containing the
            parsed configuration parameters.
        Raises:
            ValueError: If there are issues with the configuration file,
            such as missing mandatory keys, invalid formats, or duplicate keys.
        """
        try:
            with open(file_path, "r") as f:
                text = f.readlines()
        except (FileNotFoundError, PermissionError, ValueError) as e:
            ErrorsPrinter.print_error(
                f"Could not read configuration file: {e}")
            sys.exit(1)
        try:
            pairs = self._parse_key_values(text)
            self._validate_mandatory_keys(pairs)
            return self._build_configs(pairs)
        except ValueError as e:
            ErrorsPrinter.print_error(f"Configuration parsing error: {e}")
            sys.exit(1)

    def _parse_key_values(self, text: list[str]) -> Dict[str, str]:
        """Parse lines of text into a dictionary of key-value pairs,
        ignoring comments and empty lines.
        Each line should be in the format KEY=VALUE. Lines starting with '#'
        are treated as comments and are ignored,
        as well as empty lines. The keys are converted to uppercase
        for consistency.
        Args:
            text (list[str]): The lines of text to parse.
        Returns:
            Dict[str, str]: A dictionary containing the parsed key-value pairs.
        Raises:
            ValueError: If a line does not contain an '=' character or
            if there are duplicate keys.
        """
        pairs: Dict[str, str] = {}
        for line in text:
            stripped = line.strip()
            if stripped == "" or stripped.startswith("#"):
                continue
            if "=" not in stripped:
                raise ValueError(
                    f"Invalid line format: '{stripped}' (expected KEY=VALUE)"
                )
            key, value = stripped.split("=", 1)
            key = key.strip().upper()
            value = value.strip()
            if key in pairs:
                raise ValueError(f"Duplicate key '{key}'")
            pairs[key] = value
        return pairs

    def _validate_mandatory_keys(self, pairs: Dict[str, str]) -> None:
        """Ensure all mandatory keys are present.
        Args:
            pairs (Dict[str, str]): The dictionary of key-value pairs
            to validate.
        Raises:
            ValueError: If any mandatory keys are missing."""
        missing = MANDATORY_KEYS - pairs.keys()
        if missing:
            raise ValueError(
                f"Missing mandatory keys: {', '.join(sorted(missing))}")

    def _parse_coordinates(self, value: str, key_name: str) -> tuple[int, int]:
        """Parse a coordinate string in the format 'x,y'
        into a tuple of integers.
        Args:
            value (str): The coordinate string to parse.
            key_name (str): The name of the key being parsed,
            used for error messages.
        Returns:
            tuple[int, int]: A tuple containing the x and y coordinates
            as integers.
        Raises:
            ValueError: If the coordinate string is not in the correct format
            or if the coordinates cannot be converted to integers.
        """
        parts = [p.strip() for p in value.split(",")]
        if len(parts) != 2:
            raise ValueError(f"{key_name} must be in 'x,y' format, "
                             f"got: '{value}'")
        try:
            return (int(parts[0]), int(parts[1]))
        except ValueError:
            raise ValueError(f"{key_name} coordinates must be integers, "
                             f"got: '{value}'")

    def _parse_bool(self, value: str, key_name: str) -> bool:
        """Parse a boolean string (true/false/yes/no/1/0).
        Args:
            value (str): The string to parse as a boolean.
            key_name (str): The name of the key being parsed,
            used for error messages.
        Returns:
            bool: The parsed boolean value.
        Raises:
            ValueError: If the string cannot be parsed as a boolean.
        """
        if value.lower() in ("true", "yes", "1"):
            return True
        if value.lower() in ("false", "no", "0"):
            return False
        raise ValueError(f"{key_name} must be a boolean (true/false), "
                         f"got: '{value}'")

    def _build_configs(self, pairs: Dict[str, str]) -> Configs:
        """Build a Configs dataclass from the parsed key-value pairs.
        Type conversion (int, bool, tuple) happens here; semantic validation is
        delegated to :meth:`Configs.__post_init__`.
        Args:
            pairs (Dict[str, str]): The dictionary of parsed key-value pairs.
        Returns:
            Configs: An instance of the Configs dataclass containing
            the configuration parameters.
        Raises:
            ValueError: If there are issues with the values
            (e.g., non-integer dimensions, invalid boolean values)
            or if Configs validation fails.
        """
        try:
            width = int(pairs["WIDTH"])
            height = int(pairs["HEIGHT"])
        except ValueError:
            raise ValueError("WIDTH and HEIGHT must be integers")

        logo_start_point_x = int(pairs["LOGO_START_POINT_X"])
        logo_start_point_y = int(pairs["LOGO_START_POINT_Y"])

        entry = self._parse_coordinates(pairs["ENTRY"], "ENTRY")
        exit = self._parse_coordinates(pairs["EXIT"], "EXIT")
        output_file = pairs["OUTPUT_FILE"]
        is_perfect = self._parse_bool(pairs["PERFECT"], "PERFECT")
        seed = int(pairs.get("SEED", "0")) if pairs.get("SEED") else 0
        logo_token = pairs.get("LOGO_SPECIAL_TOKEN", "")
        logo_color = (
            int(pairs.get("LOGO_COLOR", "37"))
            if pairs.get("LOGO_COLOR") else 37
        )
        use_ascii = self._parse_bool(pairs.get("USE_ASCII", "false"),
                                     "USE_ASCII")

        # Configs.__post_init__ performs all semantic validation and raises
        # ValueError with a descriptive message on any constraint violation.
        return Configs(
            width=width,
            height=height,
            entry=entry,
            exit=exit,
            output_file=output_file,
            is_perfect=is_perfect,
            seed=seed,
            logo_special_token=logo_token,
            logo_start_point=(logo_start_point_x, logo_start_point_y),
            logo_color=logo_color,
            use_ascii=use_ascii,
        )
