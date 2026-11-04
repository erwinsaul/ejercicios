defmodule Main do
  def main() do
    n = IO.gets("") |> String.trim() |> String.to_integer()
    lista =
      IO.binread(:stdio, :all)
      |> String.trim()
      |> String.split("\n")
      |> Enum.map( fn x ->
        [h, b, k] =
          x
          |> String.split()
          |> Enum.map(&String.to_integer/1)
        {h, b, k}
      end)
    r =
      lista
      |> Enum.map( fn {h, b, k} ->
        t = if h>b, do: 0, else: b-h
        t*k
      end)
      |> Enum.sum()
    IO.puts(r)
  end
end
