class Settings:
	threshold_id = "MIMESVC_THRESHOLD"
	buffer_size_id = "MIMESVC_BUFFER_SIZE"

	def __init__(self, threshold: int, buffer_size: int):
		self.threshold = threshold
		self.buffer_size = buffer_size

	def __repr__(self):
		return "Settings(%r)" % (self.threshold)
