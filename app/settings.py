class Settings:
	threshold_id = "MIMESVC_THRESHOLD"
	buffer_size_id = "MIMESVC_BUFFER_SIZE"
	memory_limit_id = "MIMESVC_MEM_LIMIT"

	def __init__(self, threshold: float, buffer_size: int, mem_limit: int):
		if threshold < 0 or buffer_size < 0 or mem_limit < 0:
			raise ValueError("Found negative value(s)")

		self.threshold = threshold
		self.buffer_size = buffer_size
		self.memory_limit = mem_limit

	def __repr__(self):
		return "Settings(%r, %r, %r)" % (self.threshold, self.buffer_size, self.memory_limit)
