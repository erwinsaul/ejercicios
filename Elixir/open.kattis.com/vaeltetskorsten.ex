defmodule Main do
  def main() do
    n = IO.gets("") |> String.trim() |> String.to_integer()
    lista =
      IO.binread(:stdio, :all)
      |> String.trim()
      |> String.split("\n")
      |> Enum.map(fn x ->
        [a, b] = x |> String.split()
        {String.to_integer(a), b}
      end)
    r = lista
      |> Enum.filter(fn {a, b} ->
        b == "nej"
      end)
      |> Enum.map(fn {a, _b} -> a end)
      |> Enum.max()
    IO.puts(r)
  end
end
